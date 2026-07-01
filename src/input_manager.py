"""
input_manager.py

Discover and route input files to the correct parser.

Scans a directory structure for supported file types
(CSV, PDF, TXT) and returns a list of discovered sources
categorized by type.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger(__name__)


@dataclass
class DiscoveredSource:
    """A discovered input file with its detected type."""

    file_path: Path
    source_type: str  # "csv" | "pdf" | "txt"


# Supported file extensions and their source types
_EXTENSION_MAP: dict[str, str] = {
    ".csv": "csv",
    ".pdf": "pdf",
    ".txt": "txt",
}


def discover_sources(
    csv_path: Path | None = None,
    resume_dir: Path | None = None,
) -> list[DiscoveredSource]:
    """
    Discover all input files for the pipeline.

    Args:
        csv_path:
            Path to a recruiter CSV file (optional).

        resume_dir:
            Path to a directory containing resume files
            (PDF and TXT, optional).

    Returns:
        List of DiscoveredSource objects, each containing
        the file path and detected source type.
    """

    sources: list[DiscoveredSource] = []

    # -------------------------------------------------------
    # CSV source
    # -------------------------------------------------------

    if csv_path:
        csv_path = Path(csv_path)

        if csv_path.exists() and csv_path.is_file():
            sources.append(
                DiscoveredSource(
                    file_path=csv_path,
                    source_type="csv",
                )
            )
            logger.info(
                "Discovered CSV source: %s",
                csv_path,
            )
        else:
            logger.warning(
                "CSV path does not exist or is not a file: %s",
                csv_path,
            )

    # -------------------------------------------------------
    # Resume sources
    # -------------------------------------------------------

    if resume_dir:
        resume_dir = Path(resume_dir)

        if resume_dir.exists() and resume_dir.is_dir():
            for file_path in sorted(resume_dir.iterdir()):
                if not file_path.is_file():
                    continue

                ext = file_path.suffix.lower()

                if ext in _EXTENSION_MAP:
                    sources.append(
                        DiscoveredSource(
                            file_path=file_path,
                            source_type=_EXTENSION_MAP[ext],
                        )
                    )

            resume_count = sum(
                1 for s in sources
                if s.source_type in ("pdf", "txt")
            )

            logger.info(
                "Discovered %d resume file(s) in %s",
                resume_count,
                resume_dir,
            )
        else:
            logger.warning(
                "Resume directory does not exist: %s",
                resume_dir,
            )

    logger.info(
        "Total sources discovered: %d",
        len(sources),
    )

    return sources
