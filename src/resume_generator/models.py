"""
models.py

Data models used by the Resume Generator.

This module defines the Resume data model that acts as the
contract between the Content Generator, Template Manager,
PDF Generator, and future export modules.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(slots=True)
class Resume:
    """
    Represents a generated candidate resume.

    This object contains all structured resume information
    before it is rendered into PDF, DOCX, JSON, or any
    other output format.
    """

    # ======================================================
    # Basic Candidate Information
    # ======================================================

    candidate_id: str

    full_name: str

    title: str

    headline: str

    experience_years: str

    email: str

    phone: str

    location: str

    current_company: str

    # ======================================================
    # Resume Sections
    # ======================================================

    summary: str

    skills: list[str] = field(default_factory=list)

    experience: list[str] = field(default_factory=list)

    projects: list[str] = field(default_factory=list)

    certifications: list[str] = field(default_factory=list)

    achievements: list[str] = field(default_factory=list)

    education: list[str] = field(default_factory=list)

    # ======================================================
    # Helper Methods
    # ======================================================

    def total_skills(self) -> int:
        """
        Return the total number of technical skills.
        """
        return len(self.skills)

    def total_projects(self) -> int:
        """
        Return the total number of projects.
        """
        return len(self.projects)

    def total_certifications(self) -> int:
        """
        Return the total number of certifications.
        """
        return len(self.certifications)

    def total_experience_points(self) -> int:
        """
        Return the total number of experience bullet points.
        """
        return len(self.experience)

    def total_achievements(self) -> int:
        """
        Return the total number of achievements.
        """
        return len(self.achievements)

    def total_education_entries(self) -> int:
        """
        Return the total number of education entries.
        """
        return len(self.education)

    def is_complete(self) -> bool:
        """
        Perform a lightweight completeness check.

        This is NOT business validation.
        It simply checks whether the essential
        resume fields contain values.
        """

        required_fields = [
            self.candidate_id,
            self.full_name,
            self.title,
            self.headline,
            self.experience_years,
            self.email,
            self.phone,
            self.location,
            self.current_company,
            self.summary,
        ]

        return all(
            bool(str(value).strip())
            for value in required_fields
        )

    def to_dict(self) -> dict[str, Any]:
        """
        Convert the Resume object into a dictionary.

        Useful for:

        - JSON export
        - Logging
        - Unit Testing
        - Debugging
        """

        return asdict(self)

    @classmethod
    def from_dict(
        cls,
        data: dict[str, Any],
    ) -> "Resume":
        """
        Create a Resume object from a dictionary.

        Args:
            data:
                Dictionary representation of a Resume.

        Returns:
            Resume instance.
        """

        return cls(**data)
    
# ==========================================================
# Parsed Resume Model
# ==========================================================

@dataclass(slots=True)
class ParsedResume:
    """
    Represents structured information extracted
    from a resume PDF.
    """

    candidate_name: str
    title: str
    email: str
    phone: str
    location: str

    summary: str

    skills: list[str] = field(default_factory=list)

    experience: list[str] = field(default_factory=list)

    projects: list[str] = field(default_factory=list)

    education: dict[str, str] = field(default_factory=dict)

    certifications: list[str] = field(default_factory=list)

    achievements: list[str] = field(default_factory=list)