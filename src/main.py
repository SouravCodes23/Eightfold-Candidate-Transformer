"""
main.py

CLI entrypoint for the Candidate Data Transformer pipeline.

Usage:
    python src/main.py
    python src/main.py --csv data/input/recruiter.csv --resumes data/input/resumes/
    python src/main.py --config data/configs/custom_config.json
    python src/main.py --help

Pipeline stages:
    1. Input Manager → discover files
    2. Parsers → extract raw candidates
    3. Merge Engine → deduplicate + merge
    4. Confidence Engine → assign scores + provenance
    5. Projection Engine → apply config
    6. Schema Validator → validate output
    7. Output Generator → write JSON files
"""

from __future__ import annotations

import json
import logging
import sys
from collections import defaultdict
from pathlib import Path
from typing import Optional

# Ensure project root is in sys.path
project_root = Path(__file__).resolve().parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

import typer

from src.confidence_engine import compute_confidence
from src.input_manager import discover_sources
from src.merge_engine import merge_candidates
from src.models.candidate import RawCandidate
from src.parsers.csv_parser import CsvParser
from src.parsers.resume_parser import ResumeParser
from src.projection_engine import load_config, project_all
from src.schema_validator import validate_all

# ==========================================================
# Logging
# ==========================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger("pipeline")

# ==========================================================
# CLI App
# ==========================================================

app = typer.Typer(
    name="candidate-transformer",
    help=(
        "Multi-Source Candidate Data Transformer. "
        "Ingests recruiter CSVs and resume PDFs, normalizes, "
        "merges, and outputs configurable canonical JSON profiles."
    ),
)


@app.command()
def run(
    csv: Optional[Path] = typer.Option(
        Path("data/input/recruiter.csv"),
        "--csv",
        help="Path to the recruiter CSV file.",
    ),
    resumes: Optional[Path] = typer.Option(
        Path("data/input/resumes"),
        "--resumes",
        help="Path to the directory containing resume PDFs/TXTs.",
    ),
    config: Path = typer.Option(
        Path("data/configs/default_config.json"),
        "--config",
        help="Path to the runtime projection config JSON.",
    ),
    output: Path = typer.Option(
        Path("data/output"),
        "--output",
        help="Output directory for generated JSON files.",
    ),
) -> None:
    """
    Run the full candidate data transformation pipeline.
    """

    print()
    print("=" * 70)
    print("  Eightfold Candidate Data Transformer")
    print("=" * 70)
    print()

    # -------------------------------------------------------
    # Stage 1: Discover Sources
    # -------------------------------------------------------

    logger.info("Stage 1: Discovering input sources...")

    sources = discover_sources(
        csv_path=csv,
        resume_dir=resumes,
    )

    if not sources:
        logger.error("No input sources found. Exiting.")
        raise typer.Exit(code=1)

    csv_count = sum(1 for s in sources if s.source_type == "csv")
    resume_count = sum(1 for s in sources if s.source_type in ("pdf", "txt"))

    print(f"  [+] Discovered: {csv_count} CSV(s), {resume_count} resume(s)")
    print()

    # -------------------------------------------------------
    # Stage 2: Parse Sources
    # -------------------------------------------------------

    logger.info("Stage 2: Parsing sources...")

    csv_parser = CsvParser()
    resume_parser = ResumeParser()

    all_raw: list[RawCandidate] = []

    for source in sources:
        if source.source_type == "csv":
            raw = csv_parser.parse(source.file_path)
        elif source.source_type in ("pdf", "txt"):
            raw = resume_parser.parse(source.file_path)
        else:
            continue

        all_raw.extend(raw)

    print(f"  [+] Parsed: {len(all_raw)} raw candidate records")
    print()

    if not all_raw:
        logger.error("No candidates parsed. Exiting.")
        raise typer.Exit(code=1)

    # -------------------------------------------------------
    # Stage 3: Merge Candidates
    # -------------------------------------------------------

    logger.info("Stage 3: Merging candidates...")

    # Group raw records by candidate_id for confidence engine
    raw_groups: dict[str, list[RawCandidate]] = defaultdict(list)
    for rc in all_raw:
        key = rc.candidate_id or rc.source_file
        raw_groups[key].append(rc)

    merged = merge_candidates(all_raw)

    print(f"  [+] Merged: {len(merged)} canonical profiles")
    print()

    # -------------------------------------------------------
    # Stage 4: Compute Confidence & Provenance
    # -------------------------------------------------------

    logger.info("Stage 4: Computing confidence scores...")

    for candidate in merged:
        raw_records = raw_groups.get(
            candidate.candidate_id, []
        )
        compute_confidence(candidate, raw_records)

    avg_confidence = (
        sum(c.overall_confidence for c in merged) / len(merged)
        if merged
        else 0.0
    )

    print(f"  [+] Average confidence: {avg_confidence:.2f}")
    print()

    # -------------------------------------------------------
    # Stage 5: Write Canonical Output
    # -------------------------------------------------------

    logger.info("Stage 5: Writing canonical output...")

    output.mkdir(parents=True, exist_ok=True)

    canonical_dicts = [
        c.model_dump(mode="json")
        for c in merged
    ]

    canonical_path = output / "canonical_profiles.json"

    with open(canonical_path, "w", encoding="utf-8") as f:
        json.dump(
            canonical_dicts,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(f"  [+] Canonical profiles -> {canonical_path}")

    # -------------------------------------------------------
    # Stage 6: Apply Projection Config
    # -------------------------------------------------------

    logger.info("Stage 6: Applying projection config...")

    projection_config = load_config(config)
    projected = project_all(canonical_dicts, projection_config)

    # -------------------------------------------------------
    # Stage 7: Validate Output
    # -------------------------------------------------------

    logger.info("Stage 7: Validating projected output...")

    errors = validate_all(projected, projection_config)

    if errors:
        print(f"  [WARN] Validation warnings: {len(errors)}")
        for err in errors[:5]:
            print(f"     - {err}")
    else:
        print("  [OK] Schema validation passed")

    # -------------------------------------------------------
    # Stage 8: Write Projected Output
    # -------------------------------------------------------

    projected_path = output / "projected_profiles.json"

    with open(projected_path, "w", encoding="utf-8") as f:
        json.dump(
            projected,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(f"  [+] Projected profiles -> {projected_path}")

    # -------------------------------------------------------
    # Summary
    # -------------------------------------------------------

    print()
    print("=" * 70)
    print("  Pipeline Complete")
    print("=" * 70)
    print(f"  Candidates processed : {len(merged)}")
    print(f"  Average confidence   : {avg_confidence:.2f}")
    print(f"  Canonical output     : {canonical_path}")
    print(f"  Projected output     : {projected_path}")
    print(f"  Config used          : {config}")
    print(f"  Validation errors    : {len(errors)}")
    print("=" * 70)
    print()


if __name__ == "__main__":
    app()
