"""
test_confidence.py

Unit tests for the Confidence Engine.
"""

from src.models.candidate import RawCandidate, CanonicalCandidate
from src.merge_engine import merge_candidates
from src.confidence_engine import compute_confidence


def test_compute_confidence():
    """
    Test confidence score assignment and provenance tracking.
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
        skills=["Python", "JavaScript"]
    )

    merged = merge_candidates([raw_pdf])
    assert len(merged) == 1
    candidate = merged[0]

    # Compute confidence
    updated_candidate = compute_confidence(candidate, [raw_pdf])

    assert updated_candidate.overall_confidence > 0.0
    assert len(updated_candidate.provenance) > 0

    # Ensure all fields mapped in provenance
    fields_with_prov = {p.field for p in updated_candidate.provenance}
    assert "full_name" in fields_with_prov
    assert "emails" in fields_with_prov
    assert "phones" in fields_with_prov
    assert "skills" in fields_with_prov
