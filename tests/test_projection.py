"""
test_projection.py

Unit tests for the Projection Engine.
"""

import pytest
from src.projection_engine import project_candidate, load_config
from src.models.candidate import CanonicalCandidate, SkillEntry


def test_project_candidate():
    """
    Test runtime schema projection and dot-notation paths.
    """
    canonical_candidate = CanonicalCandidate(
        candidate_id="C0001",
        full_name="Allison Hill",
        emails=["allison@example.net", "secondary@example.net"],
        phones=["+918196001338"],
        headline="Full Stack Developer",
        skills=[
            SkillEntry(name="Python", confidence=0.9, sources=["C0001.pdf"]),
            SkillEntry(name="JavaScript", confidence=0.85, sources=["C0001.pdf"])
        ],
        overall_confidence=0.88,
        provenance=[]
    )

    canonical_dict = canonical_candidate.model_dump(mode="json")

    # Simple config
    config = {
        "fields": [
            {"path": "name", "from": "full_name", "type": "string", "required": True},
            {"path": "email", "from": "emails[0]", "type": "string", "required": True},
            {"path": "skill_names", "from": "skills[].name", "type": "string[]"},
        ],
        "include_confidence": True,
        "on_missing": "null"
    }

    projected = project_candidate(canonical_dict, config)

    assert projected["name"] == "Allison Hill"
    assert projected["email"] == "allison@example.net"
    assert projected["skill_names"] == ["Python", "JavaScript"]
    assert projected["overall_confidence"] == 0.88
    assert "provenance" in projected


def test_project_missing_required_error():
    """
    Test that ValueError is raised when a required field is missing and on_missing is "error".
    """
    canonical_candidate = CanonicalCandidate(
        candidate_id="C0001",
        full_name="Allison Hill",
        emails=[],  # Empty
        phones=["+918196001338"],
    )

    canonical_dict = canonical_candidate.model_dump(mode="json")

    config = {
        "fields": [
            {"path": "name", "from": "full_name", "type": "string", "required": True},
            {"path": "email", "from": "emails[0]", "type": "string", "required": True},
        ],
        "include_confidence": False,
        "on_missing": "error"
    }

    with pytest.raises(ValueError, match="Required field 'email'"):
        project_candidate(canonical_dict, config)
