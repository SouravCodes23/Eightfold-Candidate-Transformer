"""
parser.py

Extract structured information from resume PDFs.
"""

from __future__ import annotations

from email import header
import logging
import re
from pathlib import Path

import pdfplumber

from src.resume_generator.models import ParsedResume

# ==========================================================
# Logger
# ==========================================================

logger = logging.getLogger(__name__)

class ResumeParser:
    """
    Extract structured information
    from ATS resume PDFs.
    """
    def __init__(self) -> None:
        """
        Initialize the resume parser.
        """

        logger.info(
            "Resume Parser initialized."
        )

        # ======================================================
    # PDF Text Extraction
    # ======================================================

    def _extract_text(
        self,
        pdf_path: Path,
    ) -> str:
        """
        Extract all text from a PDF.

        Args:
            pdf_path:
                Path to the resume PDF.

        Returns:
            Extracted text.
        """

        logger.info(
            "Extracting text from %s",
            pdf_path,
        )

        extracted_text = ""

        with pdfplumber.open(pdf_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:

                    extracted_text += (
                        page_text + "\n"
                    )

        return extracted_text
    # ======================================================
    # Text Cleaning
    # ======================================================

    def _clean_text(
        self,
        text: str,
    ) -> str:
        """
        Clean extracted PDF text.

        Args:
            text:
                Raw extracted text.

        Returns:
            Cleaned text.
        """

        logger.info(
            "Cleaning extracted text."
        )

        # Replace ReportLab bullet encoding
        text = text.replace(
            "(cid:127)",
            "•",
        )

        # Normalize Windows line endings
        text = text.replace(
            "\r\n",
            "\n",
        )

        # Remove trailing spaces from every line
        cleaned_lines = [
            line.strip()
            for line in text.splitlines()
        ]

        # Remove empty lines
        cleaned_lines = [
            line
            for line in cleaned_lines
            if line
        ]

        return "\n".join(
            cleaned_lines
        )
    
    # ======================================================
    # Section Detection
    # ======================================================

    def _split_sections(
        self,
        text: str,
    ) -> dict[str, str]:
        """
        Split the cleaned resume text into sections.

        Args:
            text:
                Cleaned resume text.

        Returns:
            Dictionary containing resume sections.
        """

        logger.info(
            "Splitting resume into sections."
        )

        sections = {
            "header": "",
            "summary": "",
            "skills": "",
            "experience": "",
            "projects": "",
            "education": "",
            "certifications": "",
            "achievements": "",
        }

        lines = text.splitlines()

        current_section = "header"

        section_mapping = {
        "PROFESSIONAL SUMMARY": "summary",
        "TECHNICAL SKILLS": "skills",
        "WORK EXPERIENCE": "experience",
        "PROJECTS": "projects",
        "EDUCATION": "education",
        "CERTIFICATIONS": "certifications",
        "ACHIEVEMENTS": "achievements",
        }

        for line in lines:
            line = line.strip()
            
            if not line:
                continue
            
            if line in section_mapping:
                current_section = section_mapping[line]
                
                continue
            
            sections[current_section] += (
            line + "\n"
            )

        for key in sections:
            sections[key] = sections[key].strip()

        return sections
    
    def _parse_header(
            self,
            header_text: str,
    ) -> dict[str, str]:
        """
        Parse the resume header section.

        Args:
            header_text:
            Header section extracted from the resume.

        Returns:
        Dictionary containing candidate information.
        """

        logger.info(
            "Parsing resume header."
        )

        result = {
            "candidate_name": "",
            "title": "",
            "email": "",
            "phone": "",
            "location": "",
        }  

        if not header_text.strip():
            return result

        lines = [
            line.strip()
            for line in header_text.splitlines()
            if line.strip()
            ]

        if len(lines) >= 1:
            result["candidate_name"] = lines[0]

        if len(lines) >= 2:
            result["title"] = lines[1]

        if len(lines) >= 3:

            contact_line = lines[2]

            # Extract email
            email_match = re.search(
                r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                contact_line,
            )

            if email_match:
                result["email"] = email_match.group()

            # Extract phone number
            phone_match = re.search(
                r"\+?\d[\d\s\-]{8,}\d",contact_line,
            )
            
            if phone_match:
                result["phone"] = phone_match.group().strip()
                
            # Extract location
            parts = [
                part.strip() 
                for part in contact_line.split("|")
            ]
            if parts:
                result["location"] = parts[-1]
                
        return result
    
    def _parse_summary(
            self,
            summary_text: str,
    ) -> str:
        """
        Parse the professional summary section.

        Args:
            summary_text:
            Professional summary extracted
            from the resume.

        Returns:
            Cleaned professional summary.
        """

        logger.info(
            "Parsing professional summary."
        )

        if not summary_text.strip():
            return ""
        
        summary = " ".join(
            line.strip()
            for line in summary_text.splitlines()
            if line.strip()
        )

        # Normalize repeated whitespace
        summary = " ".join(summary.split())

        return summary
    
    def _parse_skills(
            self,
            skills_text: str,
    ) -> list[str]:
        """
        Parse the technical skills section.

        Args:
        skills_text:
            Technical skills extracted
            from the resume.

        Returns:
        List of technical skills.
        """

        logger.info(
            "Parsing technical skills."
        )

        if not skills_text.strip():
            return []

        skills: list[str] = []

        for line in skills_text.splitlines():

            line = line.strip()

            if not line:
                continue

        # Remove bullet character
            if line.startswith("•"):
                line = line[1:].strip()

                skills.append(line)

        skills = list(dict.fromkeys(skills))

        return skills
    def _parse_experience(
            self,
            experience_text: str,
    ) -> list[str]:
        """
        Parse the work experience section.

        Args:
        experience_text:
            Work experience extracted
            from the resume.

        Returns:
            List of experience bullet points.
        """

        logger.info(
            "Parsing work experience."
        )

        if not experience_text.strip():
            return []

        experience: list[str] = []

        for line in experience_text.splitlines():

            line = line.strip()

            if not line:
                continue

        # Remove bullet character
            if line.startswith("•"):
                line = line[1:].strip()

            experience.append(line)

    # Remove duplicates while preserving order
        experience = list(dict.fromkeys(experience))

        return experience
    
    def _parse_projects(
            self,
            projects_text: str,
    ) -> list[str]:
        """
        Parse the projects section.

        Args:
        projects_text:
            Projects extracted from the resume.

        Returns:
            List of projects.
        """

        logger.info(
            "Parsing projects."
        )

        if not projects_text.strip():
            return []

        projects: list[str] = []

        for line in projects_text.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("•"):
                line = line[1:].strip()

            projects.append(line)

    # Remove duplicates while preserving order
        projects = list(dict.fromkeys(projects))

        return projects
    
    def _parse_education(
            self,
            education_text: str,
    ) -> dict[str, str]:
        """
        Parse the education section.

        Args:
            education_text:
            Education section extracted
            from the resume.

        Returns:
            Dictionary containing education details.
        """

        logger.info(
            "Parsing education."
        )

        result = {
            "degree": "",
            "university": "",
            "graduation_year": "",
            "gpa": "",
        }

        if not education_text.strip():
            return result

        lines = [
            line.strip()
            for line in education_text.splitlines()
            if line.strip()
        ]

        if len(lines) >= 1:
            result["degree"] = lines[0]

        if len(lines) >= 2:
            result["university"] = lines[1]

        for line in lines:

            if line.startswith("Graduation Year:"):
                result["graduation_year"] = (
                    line.replace(
                        "Graduation Year:",
                        "",
                    ).strip()
                )

            elif line.startswith("CGPA/GPA:"):
                result["gpa"] = (
                    line.replace(
                        "CGPA/GPA:",
                        "",
                    ).strip()
                )

        return result
    
    def _parse_certifications(
            self,
            certifications_text: str,
    ) -> list[str]:
        """
        Parse the certifications section.

        Args:

        certifications_text:
            Certifications extracted
            from the resume.

        Returns:
        List of certifications.
        """

        logger.info(
            "Parsing certifications."
        )

        if not certifications_text.strip():
            return []

        certifications: list[str] = []

        for line in certifications_text.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("•"):
                line = line[1:].strip()

            certifications.append(line)

    # Remove duplicates while preserving order
        certifications = list(
            dict.fromkeys(certifications)
        )

        return certifications
    
    def _parse_achievements(
            self,
            achievements_text: str,
    ) -> list[str]:
        """
        Parse the achievements section.

        Args:
        achievements_text:
            Achievements extracted
            from the resume.

        Returns:
        List of achievements.
        """

        logger.info(
            "Parsing achievements."
        )

        if not achievements_text.strip():
            return []

        achievements: list[str] = []

        for line in achievements_text.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("•"):
                line = line[1:].strip()

            achievements.append(line)

        # Remove duplicates while preserving order
        achievements = list(
            dict.fromkeys(achievements)
        )

        return achievements
    
    def parse_resume(
            self,
            pdf_path: Path,
    ) -> ParsedResume:
        """
        Parse an entire resume PDF.

        Args:
            pdf_path:
            Path to the resume PDF.

        Returns:
            ParsedResume object.
        """

        logger.info(
            "Parsing resume: %s",
            pdf_path,
        )

        # Extract raw text
        raw_text = self._extract_text(
            pdf_path,
        )

        # Clean text
        cleaned_text = self._clean_text(
            raw_text,
        )

        # Split into sections
        sections = self._split_sections(
            cleaned_text,
        )

        # Parse individual sections
        header = self._parse_header(
            sections["header"],
        )

        summary = self._parse_summary(
            sections["summary"],
        )

        skills = self._parse_skills(
            sections["skills"],
        )

        experience = self._parse_experience(
            sections["experience"],
        )

        projects = self._parse_projects(
            sections["projects"],
        )

        education = self._parse_education(
            sections["education"],
        )

        certifications = self._parse_certifications(
            sections["certifications"],
        )

        achievements = self._parse_achievements(
            sections["achievements"],
        )

        return ParsedResume(
            candidate_name=header["candidate_name"],
            title=header["title"],
            email=header["email"],
            phone=header["phone"],
            location=header["location"],
            summary=summary,
            skills=skills,
            experience=experience,
            projects=projects,
            education=education,
            certifications=certifications,
            achievements=achievements,
        )
                
    
