"""
test_merge.py

Unit tests for the Merge Engine.
"""

from src.models.candidate import RawCandidate
from src.merge_engine import merge_candidates


def test_merge_scalar_priority():
    """
    Structured source (recruiter_csv) should have priority over unstructured (resume_pdf).
    """
    raw_pdf = RawCandidate(
        candidate_id="C0001",
        source_file="C0001.pdf",
        source_type="resume_pdf",
        full_name="Allison Hill",
        emails=["allison@example.net"],
        phones=["8196001338"],
        location_raw="London, UK",
        title="Full Stack Developer",
        headline="Full Stack Developer",
    )

    raw_csv = RawCandidate(
        candidate_id="C0001",
        source_file="recruiter.csv",
        source_type="recruiter_csv",
        full_name="  Allison Hill CSV  ",
        emails=["allison.csv@example.net"],
        phones=["+91-8196001338"],
        location_raw="London, United Kingdom",
        title="Full Stack Engineer",
        headline="Full Stack Engineer",
    )

    # If raw_csv is higher priority, it should override fields in PDF
    # The merge_candidates function groups by candidate_id and processes them.
    merged = merge_candidates([raw_pdf, raw_csv])

    assert len(merged) == 1
    candidate = merged[0]
    # Names should be cleaned (trimmed) and take CSV priority
    assert candidate.full_name == "Allison Hill CSV"
    # Emails and phones should be aggregated and unique/normalized
    assert "allison.csv@example.net" in candidate.emails
    assert "allison@example.net" in candidate.emails
    assert "+918196001338" in candidate.phones


def test_merge_empty_list():
    """
    Merging an empty list should return empty list.
    """
    assert merge_candidates([]) == []
