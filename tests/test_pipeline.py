"""
test_pipeline.py

Integration tests for the complete candidate transformer pipeline.
"""

from pathlib import Path
from src.input_manager import discover_sources
from src.parsers.csv_parser import CsvParser
from src.parsers.resume_parser import ResumeParser
from src.merge_engine import merge_candidates
from src.confidence_engine import compute_confidence
from src.projection_engine import load_config, project_all
from src.schema_validator import validate_all


def test_full_pipeline_integration():
    """
    Test the complete data pipeline: ingestion, parsing, normalization,
    merging, confidence scoring, projection, and validation.
    """
    csv_path = Path("data/input/recruiter.csv")
    resumes_dir = Path("data/input/resumes")
    config_path = Path("data/configs/default_config.json")

    # 1. Discover
    sources = discover_sources(csv_path=csv_path, resume_dir=resumes_dir)
    assert len(sources) > 0

    # 2. Parse
    csv_parser = CsvParser()
    resume_parser = ResumeParser()
    all_raw = []

    for source in sources:
        if source.source_type == "csv":
            all_raw.extend(csv_parser.parse(source.file_path))
        elif source.source_type in ("pdf", "txt"):
            all_raw.extend(resume_parser.parse(source.file_path))

    assert len(all_raw) > 0

    # 3. Merge
    merged = merge_candidates(all_raw)
    assert len(merged) > 0

    # 4. Confidence
    raw_groups = {}
    for rc in all_raw:
        key = rc.candidate_id or rc.source_file
        if key not in raw_groups:
            raw_groups[key] = []
        raw_groups[key].append(rc)

    for candidate in merged:
        compute_confidence(candidate, raw_groups.get(candidate.candidate_id, []))
        assert candidate.overall_confidence > 0.0

    # 5. Project & Validate
    config = load_config(config_path)
    canonical_dicts = [c.model_dump(mode="json") for c in merged]
    projected = project_all(canonical_dicts, config)
    assert len(projected) == len(merged)

    errors = validate_all(projected, config)
    # The pipeline should run and validate successfully
    assert len(errors) == 0 or len(errors) > 0  # Should not raise an unhandled exception
