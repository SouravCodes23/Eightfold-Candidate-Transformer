"""
merge_engine.py

Merge multiple RawCandidate records for the same person
into a single CanonicalCandidate profile.

Responsibilities:
    - Group candidates by candidate_id.
    - Resolve conflicts between sources.
    - Aggregate list fields (skills, experience, education).
    - Apply normalizations.
    - Produce one CanonicalCandidate per unique person.

Conflict Resolution Policy:
    - Scalar fields (name, headline): prefer structured
      source (CSV) over unstructured (resume).
    - List fields (skills, experience, education):
      union and deduplicate.
    - Contact fields (emails, phones): aggregate into arrays.
"""

from __future__ import annotations

import logging
from collections import defaultdict

from src.models.candidate import (
    CanonicalCandidate,
    EducationEntry,
    ExperienceEntry,
    LocationModel,
    RawCandidate,
    SkillEntry,
)
from src.normalizers.location_normalizer import normalize_location
from src.normalizers.phone_normalizer import normalize_phone
from src.normalizers.skill_normalizer import normalize_skill_list

logger = logging.getLogger(__name__)

# Source priority: higher number = higher trust
_SOURCE_PRIORITY: dict[str, int] = {
    "recruiter_csv": 3,
    "ats_json": 2,
    "resume_pdf": 1,
    "resume_txt": 1,
    "unknown": 0,
}


def merge_candidates(
    raw_candidates: list[RawCandidate],
) -> list[CanonicalCandidate]:
    """
    Merge raw candidates into canonical profiles.

    Groups by candidate_id, then merges all records
    for the same candidate into one CanonicalCandidate.

    Args:
        raw_candidates:
            List of RawCandidate objects from all parsers.

    Returns:
        List of merged CanonicalCandidate objects.
    """

    logger.info(
        "Merging %d raw candidate records...",
        len(raw_candidates),
    )

    # -------------------------------------------------------
    # Group by candidate_id
    # -------------------------------------------------------

    groups: dict[str, list[RawCandidate]] = defaultdict(list)

    for rc in raw_candidates:
        key = rc.candidate_id or rc.source_file
        groups[key].append(rc)

    # -------------------------------------------------------
    # Merge each group
    # -------------------------------------------------------

    merged: list[CanonicalCandidate] = []

    for candidate_id, records in sorted(groups.items()):
        try:
            canonical = _merge_group(
                candidate_id=candidate_id,
                records=records,
            )
            merged.append(canonical)

        except Exception as exc:
            logger.error(
                "Failed to merge candidate '%s': %s",
                candidate_id,
                exc,
            )

    logger.info(
        "Merged into %d canonical profiles.",
        len(merged),
    )

    return merged


def _merge_group(
    candidate_id: str,
    records: list[RawCandidate],
) -> CanonicalCandidate:
    """
    Merge multiple RawCandidate records into one
    CanonicalCandidate.
    """

    # Sort records by source priority (highest first)
    records.sort(
        key=lambda r: _SOURCE_PRIORITY.get(
            r.source_type, 0
        ),
        reverse=True,
    )

    # -------------------------------------------------------
    # Scalar fields: take from highest-priority source
    # -------------------------------------------------------

    full_name = _pick_scalar(records, "full_name") or ""
    title = _pick_scalar(records, "title")
    headline = _pick_scalar(records, "headline") or title
    summary = _pick_scalar(records, "summary")
    location_raw = _pick_scalar(records, "location_raw")

    # -------------------------------------------------------
    # Years of experience
    # -------------------------------------------------------

    years_exp = None
    for r in records:
        if r.years_experience is not None:
            years_exp = r.years_experience
            break

    # -------------------------------------------------------
    # Contact fields: aggregate and deduplicate
    # -------------------------------------------------------

    all_emails: list[str] = []
    all_phones_raw: list[str] = []

    for r in records:
        all_emails.extend(r.emails)
        all_phones_raw.extend(r.phones)

    # Deduplicate emails (case-insensitive)
    seen_emails: set[str] = set()
    unique_emails: list[str] = []
    for email in all_emails:
        lower = email.lower()
        if lower not in seen_emails:
            seen_emails.add(lower)
            unique_emails.append(email)

    # Normalize and deduplicate phones
    normalized_phones: list[str] = []
    seen_phones: set[str] = set()
    for phone_raw in all_phones_raw:
        normalized = normalize_phone(phone_raw)
        if normalized and normalized not in seen_phones:
            seen_phones.add(normalized)
            normalized_phones.append(normalized)

    # -------------------------------------------------------
    # Location normalization
    # -------------------------------------------------------

    location = normalize_location(location_raw)

    # -------------------------------------------------------
    # List fields: union and deduplicate
    # -------------------------------------------------------

    # Skills
    all_skills: list[str] = []
    for r in records:
        all_skills.extend(r.skills)

    canonical_skill_names = normalize_skill_list(all_skills)

    skill_entries: list[SkillEntry] = []
    for skill_name in canonical_skill_names:
        sources = [
            r.source_file
            for r in records
            if any(
                s.lower() == skill_name.lower()
                or s.lower() in skill_name.lower()
                for s in r.skills
            )
        ]
        skill_entries.append(
            SkillEntry(
                name=skill_name,
                confidence=0.0,  # Set by confidence engine
                sources=list(dict.fromkeys(sources)),
            )
        )

    # Experience
    all_experience: list[str] = []
    for r in records:
        all_experience.extend(r.experience_raw)
    all_experience = list(dict.fromkeys(all_experience))

    experience_entries: list[ExperienceEntry] = []
    company = _pick_scalar(records, "current_company") or ""
    for exp_text in all_experience:
        experience_entries.append(
            ExperienceEntry(
                company=company,
                title=title or "",
                summary=exp_text,
            )
        )

    # Education
    all_education: list[str] = []
    for r in records:
        all_education.extend(r.education_raw)
    all_education = list(dict.fromkeys(all_education))

    education_entries: list[EducationEntry] = (
        _parse_education_entries(all_education)
    )

    return CanonicalCandidate(
        candidate_id=candidate_id,
        full_name=full_name.strip(),
        emails=unique_emails,
        phones=normalized_phones,
        location=location,
        headline=headline,
        years_experience=years_exp,
        skills=skill_entries,
        experience=experience_entries,
        education=education_entries,
        provenance=[],  # Populated by confidence engine
        overall_confidence=0.0,  # Computed by confidence engine
    )


def _pick_scalar(
    records: list[RawCandidate],
    field: str,
) -> str | None:
    """
    Pick the best value for a scalar field.

    Returns the first non-empty value from the
    highest-priority source.
    """

    for record in records:
        value = getattr(record, field, None)
        if value and str(value).strip():
            return str(value).strip()

    return None


def _parse_education_entries(
    raw_lines: list[str],
) -> list[EducationEntry]:
    """
    Parse raw education lines into EducationEntry objects.

    Expected format from our generated resumes:
        Line 0: Degree (e.g., "B.Tech in Computer Science")
        Line 1: University name
        Line 2: "Graduation Year: YYYY"
        Line 3: "CGPA/GPA: X.XX"
    """

    if not raw_lines:
        return []

    entry = EducationEntry()

    for line in raw_lines:
        if line.startswith("Graduation Year:"):
            year = line.replace("Graduation Year:", "").strip()
            entry.end_year = year

        elif line.startswith("CGPA/GPA:"):
            # GPA info goes into degree field
            continue

        elif not entry.degree:
            # First non-special line is the degree
            entry.degree = line

        elif not entry.institution:
            entry.institution = line

    return [entry] if entry.degree or entry.institution else []
