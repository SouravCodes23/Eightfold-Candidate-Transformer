"""
test_parsers.py

Unit tests for CSV and Resume parsers.
"""

from pathlib import Path

import pytest

from src.parsers.csv_parser import CsvParser
from src.parsers.resume_parser import ResumeParser


# ==========================================================
# CSV Parser
# ==========================================================

class TestCsvParser:
    """Tests for recruiter CSV parsing."""

    def test_parse_existing_csv(self):
        csv_path = Path("data/input/recruiter.csv")
        if not csv_path.exists():
            pytest.skip("recruiter.csv not found")

        parser = CsvParser()
        candidates = parser.parse(csv_path)

        assert len(candidates) > 0
        assert candidates[0].source_type == "recruiter_csv"
        assert candidates[0].candidate_id is not None

    def test_parse_missing_csv(self):
        parser = CsvParser()
        candidates = parser.parse(Path("nonexistent.csv"))
        assert candidates == []

    def test_candidate_has_source_file(self):
        csv_path = Path("data/input/recruiter.csv")
        if not csv_path.exists():
            pytest.skip("recruiter.csv not found")

        parser = CsvParser()
        candidates = parser.parse(csv_path)

        assert candidates[0].source_file == "recruiter.csv"

    def test_nan_email_filtered(self):
        """Emails with invalid format should not appear."""
        csv_path = Path("data/input/recruiter.csv")
        if not csv_path.exists():
            pytest.skip("recruiter.csv not found")

        parser = CsvParser()
        candidates = parser.parse(csv_path)

        # Check row 2 (C0002) which has "john@" as email
        c0002 = [c for c in candidates if c.candidate_id == "C0002"]
        if c0002:
            # "john@" should be filtered out (no TLD)
            assert all(
                "@" in e and "." in e.split("@")[-1]
                for e in c0002[0].emails
            )


# ==========================================================
# Resume Parser
# ==========================================================

class TestResumeParser:
    """Tests for PDF resume parsing."""

    def test_parse_existing_pdf(self):
        pdf_path = Path("data/input/resumes/C0001.pdf")
        if not pdf_path.exists():
            pytest.skip("C0001.pdf not found")

        parser = ResumeParser()
        candidates = parser.parse(pdf_path)

        assert len(candidates) == 1
        c = candidates[0]
        assert c.source_type == "resume_pdf"
        assert c.candidate_id == "C0001"
        assert c.full_name is not None
        assert len(c.skills) > 0

    def test_parse_missing_file(self):
        parser = ResumeParser()
        candidates = parser.parse(Path("nonexistent.pdf"))
        assert candidates == []

    def test_parse_unsupported_extension(self):
        parser = ResumeParser()
        candidates = parser.parse(Path("test.docx"))
        assert candidates == []

    def test_resume_has_skills(self):
        pdf_path = Path("data/input/resumes/C0001.pdf")
        if not pdf_path.exists():
            pytest.skip("C0001.pdf not found")

        parser = ResumeParser()
        candidates = parser.parse(pdf_path)
        assert len(candidates[0].skills) > 0

    def test_resume_has_experience(self):
        pdf_path = Path("data/input/resumes/C0001.pdf")
        if not pdf_path.exists():
            pytest.skip("C0001.pdf not found")

        parser = ResumeParser()
        candidates = parser.parse(pdf_path)
        assert len(candidates[0].experience_raw) > 0
