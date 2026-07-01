"""
confidence_engine.py

Compute field-level confidence scores and build
provenance metadata for each CanonicalCandidate.

Confidence Scoring:
    - Base confidence from source type (CSV=0.95, PDF=0.80).
    - Boost when a normalizer validates the value (+0.05).
    - Skills get per-source tracking.
    - overall_confidence is a weighted average of all fields.

Provenance Tracking:
    - Every field gets a ProvenanceEntry recording source
      file, extraction method, confidence, and timestamp.
"""

from __future__ import annotations

import logging
from datetime import datetime

from src.config import (
    CONFIDENCE_WEIGHTS,
    FIELD_WEIGHTS,
    NORMALIZER_CONFIDENCE_BOOST,
)
from src.models.candidate import (
    CanonicalCandidate,
    ProvenanceEntry,
    RawCandidate,
)

logger = logging.getLogger(__name__)


def compute_confidence(
    canonical: CanonicalCandidate,
    raw_records: list[RawCandidate],
) -> CanonicalCandidate:
    """
    Compute confidence scores and provenance for a
    canonical candidate profile.

    Args:
        canonical:
            The merged canonical candidate.

        raw_records:
            The original raw records that were merged
            into this canonical profile.

    Returns:
        The same CanonicalCandidate with updated
        provenance and overall_confidence fields.
    """

    provenance: list[ProvenanceEntry] = []
    field_confidences: dict[str, float] = {}
    timestamp = datetime.utcnow().isoformat() + "Z"

    # -------------------------------------------------------
    # Determine primary source
    # -------------------------------------------------------

    sources = [r.source_file for r in raw_records]
    source_types = [r.source_type for r in raw_records]
    primary_source = sources[0] if sources else "unknown"
    primary_type = source_types[0] if source_types else "unknown"

    base_confidence = CONFIDENCE_WEIGHTS.get(
        primary_type, 0.5
    )

    # -------------------------------------------------------
    # Score each field
    # -------------------------------------------------------

    # full_name
    name_conf = base_confidence if canonical.full_name else 0.0
    field_confidences["full_name"] = name_conf
    provenance.append(
        ProvenanceEntry(
            field="full_name",
            value=canonical.full_name or None,
            source=primary_source,
            method="csv_column" if primary_type == "recruiter_csv" else "header_parse",
            confidence=name_conf,
            extracted_at=timestamp,
        )
    )

    # emails
    email_conf = 0.0
    if canonical.emails:
        email_conf = base_confidence + NORMALIZER_CONFIDENCE_BOOST
        email_conf = min(email_conf, 1.0)
    field_confidences["emails"] = email_conf
    provenance.append(
        ProvenanceEntry(
            field="emails",
            value=canonical.emails if canonical.emails else None,
            source=primary_source,
            method="regex_email",
            confidence=email_conf,
            extracted_at=timestamp,
        )
    )

    # phones
    phone_conf = 0.0
    if canonical.phones:
        phone_conf = base_confidence + NORMALIZER_CONFIDENCE_BOOST
        phone_conf = min(phone_conf, 1.0)
    field_confidences["phones"] = phone_conf
    provenance.append(
        ProvenanceEntry(
            field="phones",
            value=canonical.phones if canonical.phones else None,
            source=primary_source,
            method="phonenumbers_e164",
            confidence=phone_conf,
            extracted_at=timestamp,
        )
    )

    # location
    loc_conf = 0.0
    if canonical.location.city or canonical.location.country:
        loc_conf = base_confidence
    field_confidences["location"] = loc_conf
    provenance.append(
        ProvenanceEntry(
            field="location",
            value=canonical.location.model_dump() if loc_conf > 0 else None,
            source=primary_source,
            method="location_split_iso3166",
            confidence=loc_conf,
            extracted_at=timestamp,
        )
    )

    # headline
    headline_conf = base_confidence if canonical.headline else 0.0
    field_confidences["headline"] = headline_conf
    provenance.append(
        ProvenanceEntry(
            field="headline",
            value=canonical.headline,
            source=primary_source,
            method="csv_column" if primary_type == "recruiter_csv" else "header_parse",
            confidence=headline_conf,
            extracted_at=timestamp,
        )
    )

    # years_experience
    ye_conf = 0.0
    if canonical.years_experience is not None:
        ye_conf = 0.70  # Usually generated / estimated
    field_confidences["years_experience"] = ye_conf

    # skills
    skill_conf = 0.0
    if canonical.skills:
        # Average confidence across skill sources
        total = 0.0
        for skill in canonical.skills:
            sc = 0.0
            for src_file in skill.sources:
                # Find the source type for this source file
                for r in raw_records:
                    if r.source_file == src_file:
                        sc = max(
                            sc,
                            CONFIDENCE_WEIGHTS.get(
                                r.source_type, 0.5
                            ),
                        )
            skill.confidence = min(sc + NORMALIZER_CONFIDENCE_BOOST, 1.0)
            total += skill.confidence

        skill_conf = total / len(canonical.skills)

    field_confidences["skills"] = skill_conf
    provenance.append(
        ProvenanceEntry(
            field="skills",
            value=[s.name for s in canonical.skills] if canonical.skills else None,
            source=", ".join(sources),
            method="skill_normalizer",
            confidence=skill_conf,
            extracted_at=timestamp,
        )
    )

    # experience
    exp_conf = 0.0
    if canonical.experience:
        resume_sources = [
            r for r in raw_records
            if r.source_type in ("resume_pdf", "resume_txt")
        ]
        exp_conf = CONFIDENCE_WEIGHTS.get(
            "resume_pdf", 0.80
        ) if resume_sources else base_confidence * 0.7

    field_confidences["experience"] = exp_conf
    provenance.append(
        ProvenanceEntry(
            field="experience",
            value=f"{len(canonical.experience)} entries" if canonical.experience else None,
            source=", ".join(sources),
            method="section_parse",
            confidence=exp_conf,
            extracted_at=timestamp,
        )
    )

    # education
    edu_conf = 0.0
    if canonical.education:
        edu_conf = CONFIDENCE_WEIGHTS.get(
            "resume_pdf", 0.80
        )
    field_confidences["education"] = edu_conf
    provenance.append(
        ProvenanceEntry(
            field="education",
            value=f"{len(canonical.education)} entries" if canonical.education else None,
            source=", ".join(sources),
            method="section_parse",
            confidence=edu_conf,
            extracted_at=timestamp,
        )
    )

    # links (we don't have link sources yet)
    field_confidences["links"] = 0.0

    # -------------------------------------------------------
    # Compute overall confidence (weighted average)
    # -------------------------------------------------------

    total_weight = 0.0
    weighted_sum = 0.0

    for field_name, weight in FIELD_WEIGHTS.items():
        conf = field_confidences.get(field_name, 0.0)
        weighted_sum += conf * weight
        total_weight += weight

    overall = (
        round(weighted_sum / total_weight, 4)
        if total_weight > 0
        else 0.0
    )

    # -------------------------------------------------------
    # Update canonical candidate
    # -------------------------------------------------------

    canonical.provenance = provenance
    canonical.overall_confidence = overall

    logger.info(
        "Confidence for '%s': %.2f",
        canonical.candidate_id,
        overall,
    )

    return canonical
