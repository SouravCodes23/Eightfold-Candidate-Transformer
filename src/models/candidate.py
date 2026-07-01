"""
candidate.py

Pydantic data models for the Candidate Data Transformer pipeline.

Defines:
    - ProvenanceEntry: tracks where each field value came from.
    - SkillEntry: a single skill with confidence and source tracking.
    - ExperienceEntry: a single work experience record.
    - EducationEntry: a single education record.
    - LocationModel: structured city/region/country representation.
    - LinksModel: candidate web presence links.
    - RawCandidate: intermediate model after parsing, before normalization.
    - CanonicalCandidate: the unified, normalized output profile.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


# ==========================================================
# Provenance
# ==========================================================

class ProvenanceEntry(BaseModel):
    """
    Tracks where a specific field value originated.

    Every field in the canonical profile carries provenance
    so downstream consumers can trace any value back to its
    source file and extraction method.
    """

    field: str
    value: Any = None
    source: str = ""
    method: str = ""
    confidence: float = 0.0
    extracted_at: str = Field(
        default_factory=lambda: datetime.utcnow().isoformat() + "Z"
    )


# ==========================================================
# Nested Models
# ==========================================================

class SkillEntry(BaseModel):
    """A single skill with confidence and source tracking."""

    name: str
    confidence: float = 0.0
    sources: list[str] = Field(default_factory=list)


class ExperienceEntry(BaseModel):
    """A single work experience record."""

    company: str = ""
    title: str = ""
    start: Optional[str] = None  # YYYY-MM
    end: Optional[str] = None    # YYYY-MM or "Present"
    summary: str = ""


class EducationEntry(BaseModel):
    """A single education record."""

    institution: str = ""
    degree: str = ""
    field: str = ""
    end_year: Optional[str] = None  # YYYY


class LocationModel(BaseModel):
    """Structured location with ISO-3166 country code."""

    city: str = ""
    region: str = ""
    country: str = ""  # ISO-3166-1 alpha-2


class LinksModel(BaseModel):
    """Candidate web presence links."""

    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None
    other: list[str] = Field(default_factory=list)


# ==========================================================
# Raw Candidate (after parsing, before normalization)
# ==========================================================

class RawCandidate(BaseModel):
    """
    Intermediate candidate record produced by a parser.

    This is a flat, unvalidated representation of the data
    extracted from a single source file. Fields may contain
    raw, unnormalized values (e.g., phone as free-text).

    Multiple RawCandidate objects for the same person are
    later merged into one CanonicalCandidate.
    """

    candidate_id: Optional[str] = None
    source_file: str = ""
    source_type: str = ""  # "recruiter_csv" | "resume_pdf" | "resume_txt"

    full_name: Optional[str] = None
    emails: list[str] = Field(default_factory=list)
    phones: list[str] = Field(default_factory=list)
    location_raw: Optional[str] = None
    current_company: Optional[str] = None
    title: Optional[str] = None
    headline: Optional[str] = None

    summary: Optional[str] = None
    skills: list[str] = Field(default_factory=list)
    experience_raw: list[str] = Field(default_factory=list)
    education_raw: list[str] = Field(default_factory=list)
    certifications: list[str] = Field(default_factory=list)
    achievements: list[str] = Field(default_factory=list)
    projects: list[str] = Field(default_factory=list)

    years_experience: Optional[float] = None


# ==========================================================
# Canonical Candidate (final unified profile)
# ==========================================================

class CanonicalCandidate(BaseModel):
    """
    The unified, normalized candidate profile.

    This is the assignment's "default output schema" — one
    clean, canonical, configurable profile per candidate.

    Every field is traceable via the provenance array.
    """

    candidate_id: str
    full_name: str = ""
    emails: list[str] = Field(default_factory=list)
    phones: list[str] = Field(default_factory=list)
    location: LocationModel = Field(default_factory=LocationModel)
    links: LinksModel = Field(default_factory=LinksModel)
    headline: Optional[str] = None
    years_experience: Optional[float] = None

    skills: list[SkillEntry] = Field(default_factory=list)
    experience: list[ExperienceEntry] = Field(default_factory=list)
    education: list[EducationEntry] = Field(default_factory=list)

    provenance: list[ProvenanceEntry] = Field(default_factory=list)
    overall_confidence: float = 0.0
