"""
resume_parser.py

Parse PDF and TXT resume files into RawCandidate objects.

Uses pdfplumber for PDF text extraction and regex/heuristic
methods for section splitting and field extraction.

Handles:
    - PDF and TXT file formats.
    - Corrupted or empty files (graceful degradation).
    - Candidate ID extraction from filename.
    - Section-based parsing (header, summary, skills, etc.).
"""

from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Optional

import pdfplumber

from src.models.candidate import RawCandidate
from src.parsers.base import BaseParser

logger = logging.getLogger(__name__)


class ResumeParser(BaseParser):
    """
    Parse PDF and TXT resume files into RawCandidate objects.
    """

    # Section header keywords used in our generated PDFs
    _SECTION_MAP: dict[str, str] = {
        "PROFESSIONAL SUMMARY": "summary",
        "SUMMARY": "summary",
        "TECHNICAL SKILLS": "skills",
        "SKILLS": "skills",
        "WORK EXPERIENCE": "experience",
        "EXPERIENCE": "experience",
        "PROJECTS": "projects",
        "EDUCATION": "education",
        "CERTIFICATIONS": "certifications",
        "ACHIEVEMENTS": "achievements",
    }

    def parse(
        self,
        file_path: Path,
    ) -> list[RawCandidate]:
        """
        Parse a resume file and return a RawCandidate.

        Args:
            file_path:
                Path to a PDF or TXT resume file.

        Returns:
            List containing one RawCandidate, or empty
            list if the file cannot be parsed.
        """

        logger.info(
            "Parsing resume: %s",
            file_path,
        )

        try:
            if file_path.suffix.lower() == ".pdf":
                raw_text = self._extract_pdf_text(file_path)
            elif file_path.suffix.lower() == ".txt":
                raw_text = self._extract_txt_text(file_path)
            else:
                logger.warning(
                    "Unsupported resume format: %s",
                    file_path.suffix,
                )
                return []

            if not raw_text or not raw_text.strip():
                logger.warning(
                    "No text extracted from: %s",
                    file_path,
                )
                return []

            cleaned = self._clean_text(raw_text)
            sections = self._split_sections(cleaned)
            candidate = self._build_candidate(
                sections=sections,
                file_path=file_path,
            )

            return [candidate]

        except Exception as exc:
            logger.error(
                "Failed to parse resume '%s': %s",
                file_path,
                exc,
            )
            return []

    # ======================================================
    # Text Extraction
    # ======================================================

    def _extract_pdf_text(
        self,
        pdf_path: Path,
    ) -> str:
        """Extract all text from a PDF using pdfplumber."""

        text_parts: list[str] = []

        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)

        return "\n".join(text_parts)

    def _extract_txt_text(
        self,
        txt_path: Path,
    ) -> str:
        """Read all text from a TXT file."""

        return txt_path.read_text(encoding="utf-8")

    # ======================================================
    # Text Cleaning
    # ======================================================

    def _clean_text(
        self,
        text: str,
    ) -> str:
        """
        Clean extracted text.

        - Replace ReportLab bullet encoding.
        - Normalize line endings.
        - Strip trailing whitespace.
        - Remove blank lines.
        """

        text = text.replace("(cid:127)", "•")
        text = text.replace("\r\n", "\n")

        cleaned_lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        return "\n".join(cleaned_lines)

    # ======================================================
    # Section Splitting
    # ======================================================

    def _split_sections(
        self,
        text: str,
    ) -> dict[str, str]:
        """
        Split cleaned text into named sections.

        Returns:
            Dictionary mapping section names to their
            text content.
        """

        sections: dict[str, str] = {
            "header": "",
            "summary": "",
            "skills": "",
            "experience": "",
            "projects": "",
            "education": "",
            "certifications": "",
            "achievements": "",
        }

        current_section = "header"

        for line in text.splitlines():
            stripped = line.strip()

            if not stripped:
                continue

            if stripped.upper() in self._SECTION_MAP:
                current_section = self._SECTION_MAP[
                    stripped.upper()
                ]
                continue

            sections[current_section] += stripped + "\n"

        # Strip trailing whitespace from all sections
        for key in sections:
            sections[key] = sections[key].strip()

        return sections

    # ======================================================
    # Header Parsing
    # ======================================================

    def _parse_header(
        self,
        header_text: str,
    ) -> dict[str, Optional[str]]:
        """
        Parse the header section for name, title,
        email, phone, and location.
        """

        result: dict[str, Optional[str]] = {
            "candidate_name": None,
            "title": None,
            "email": None,
            "phone": None,
            "location": None,
        }

        if not header_text:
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

            # Extract phone
            phone_match = re.search(
                r"\+?\d[\d\s\-]{8,}\d",
                contact_line,
            )
            if phone_match:
                result["phone"] = phone_match.group().strip()

            # Extract location (last pipe-separated segment)
            parts = [
                p.strip()
                for p in contact_line.split("|")
            ]
            if parts:
                result["location"] = parts[-1]

        return result

    # ======================================================
    # Section Parsers
    # ======================================================

    def _parse_bullet_list(
        self,
        text: str,
    ) -> list[str]:
        """
        Parse a section of bullet-pointed text into a list.
        Removes bullet characters and deduplicates.
        """

        if not text:
            return []

        items: list[str] = []

        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            if line.startswith("•"):
                line = line[1:].strip()
            if line:
                items.append(line)

        # Deduplicate preserving order
        return list(dict.fromkeys(items))

    def _parse_education(
        self,
        education_text: str,
    ) -> list[str]:
        """Parse education section into a list of entries."""

        if not education_text:
            return []

        return [
            line.strip()
            for line in education_text.splitlines()
            if line.strip()
        ]

    def _parse_summary(
        self,
        summary_text: str,
    ) -> str:
        """Parse summary into a single cleaned string."""

        if not summary_text:
            return ""

        summary = " ".join(
            line.strip()
            for line in summary_text.splitlines()
            if line.strip()
        )

        return " ".join(summary.split())

    # ======================================================
    # Candidate Builder
    # ======================================================

    def _extract_candidate_id(
        self,
        file_path: Path,
    ) -> Optional[str]:
        """
        Extract candidate ID from the filename.

        E.g., "C0001.pdf" → "C0001"
        """

        stem = file_path.stem  # filename without extension

        if re.match(r"^C\d+$", stem):
            return stem

        return None

    def _build_candidate(
        self,
        sections: dict[str, str],
        file_path: Path,
    ) -> RawCandidate:
        """
        Build a RawCandidate from parsed sections.
        """

        header = self._parse_header(sections["header"])

        # Extract emails
        emails: list[str] = []
        if header["email"]:
            emails.append(header["email"])

        # Extract phones
        phones: list[str] = []
        if header["phone"]:
            phones.append(header["phone"])

        return RawCandidate(
            candidate_id=self._extract_candidate_id(file_path),
            source_file=file_path.name,
            source_type="resume_pdf" if file_path.suffix.lower() == ".pdf" else "resume_txt",
            full_name=header["candidate_name"],
            emails=emails,
            phones=phones,
            location_raw=header["location"],
            title=header["title"],
            headline=header["title"],
            summary=self._parse_summary(sections["summary"]),
            skills=self._parse_bullet_list(sections["skills"]),
            experience_raw=self._parse_bullet_list(sections["experience"]),
            education_raw=self._parse_education(sections["education"]),
            certifications=self._parse_bullet_list(sections["certifications"]),
            achievements=self._parse_bullet_list(sections["achievements"]),
            projects=self._parse_bullet_list(sections["projects"]),
        )
