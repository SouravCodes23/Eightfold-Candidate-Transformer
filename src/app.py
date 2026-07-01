"""
app.py

Minimal Flask web UI for the Candidate Data Transformer.

Provides a single-page interface to:
    - View input sources.
    - Edit projection config.
    - Run the pipeline.
    - View canonical and projected JSON output side-by-side.
"""

from __future__ import annotations

import json
import logging
import sys
from collections import defaultdict
from pathlib import Path

from flask import Flask, jsonify, render_template, request

# Ensure project root is in sys.path
project_root = Path(__file__).resolve().parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.confidence_engine import compute_confidence
from src.input_manager import discover_sources
from src.merge_engine import merge_candidates
from src.models.candidate import RawCandidate
from src.parsers.csv_parser import CsvParser
from src.parsers.resume_parser import ResumeParser
from src.projection_engine import load_config, project_all
from src.schema_validator import validate_all

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
)

logger = logging.getLogger("web_ui")

app = Flask(
    __name__,
    template_folder=str(
        Path(__file__).parent / "templates"
    ),
)


@app.route("/")
def index():
    """Render the main UI page."""
    return render_template("index.html")


@app.route("/api/run", methods=["POST"])
def run_pipeline():
    """
    Run the pipeline via AJAX and return results.

    Expects JSON body:
        {
            "csv_path": "data/input/recruiter.csv",
            "resume_dir": "data/input/resumes",
            "config": { ... }  // projection config object
        }
    """

    try:
        body = request.get_json() or {}

        csv_path = Path(body.get(
            "csv_path",
            "data/input/recruiter.csv",
        ))
        resume_dir = Path(body.get(
            "resume_dir",
            "data/input/resumes",
        ))
        config = body.get("config")

        # Load default config if none provided
        if not config:
            config_path = Path("data/configs/default_config.json")
            if config_path.exists():
                config = load_config(config_path)
            else:
                config = {"fields": [], "include_confidence": True, "on_missing": "null"}

        # Stage 1: Discover
        sources = discover_sources(
            csv_path=csv_path,
            resume_dir=resume_dir,
        )

        # Stage 2: Parse
        csv_parser = CsvParser()
        resume_parser = ResumeParser()
        all_raw: list[RawCandidate] = []

        for source in sources:
            if source.source_type == "csv":
                all_raw.extend(csv_parser.parse(source.file_path))
            elif source.source_type in ("pdf", "txt"):
                all_raw.extend(resume_parser.parse(source.file_path))

        # Stage 3: Merge
        raw_groups: dict[str, list[RawCandidate]] = defaultdict(list)
        for rc in all_raw:
            raw_groups[rc.candidate_id or rc.source_file].append(rc)

        merged = merge_candidates(all_raw)

        # Stage 4: Confidence
        for candidate in merged:
            raw_records = raw_groups.get(candidate.candidate_id, [])
            compute_confidence(candidate, raw_records)

        # Stage 5: Canonical output
        canonical_dicts = [
            c.model_dump(mode="json") for c in merged
        ]

        # Stage 6: Project
        projected = project_all(canonical_dicts, config)

        # Stage 7: Validate
        errors = validate_all(projected, config)

        return jsonify({
            "success": True,
            "stats": {
                "sources_found": len(sources),
                "raw_records": len(all_raw),
                "merged_profiles": len(merged),
                "validation_errors": len(errors),
            },
            "canonical": canonical_dicts,
            "projected": projected,
            "errors": [str(e) for e in errors],
        })

    except Exception as exc:
        logger.error("Pipeline error: %s", exc, exc_info=True)
        return jsonify({
            "success": False,
            "error": str(exc),
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
    )
