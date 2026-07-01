"""
csv_parser.py

Parse recruiter CSV exports into RawCandidate objects.

Handles:
    - Missing columns gracefully (null, never crash).
    - Whitespace cleaning.
    - NaN / empty value detection.
    - Source provenance tagging.
"""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

from src.models.candidate import RawCandidate
from src.parsers.base import BaseParser

logger = logging.getLogger(__name__)


class CsvParser(BaseParser):
    """
    Parse a recruiter CSV file into RawCandidate objects.

    Each row in the CSV becomes one RawCandidate with
    source_type = "recruiter_csv".
    """

    def parse(
        self,
        file_path: Path,
    ) -> list[RawCandidate]:
        """
        Parse a CSV file and return RawCandidate objects.

        Args:
            file_path:
                Path to the recruiter CSV file.

        Returns:
            List of RawCandidate objects, one per row.
        """

        logger.info(
            "Parsing CSV file: %s",
            file_path,
        )

        try:
            df = pd.read_csv(file_path)
        except Exception as exc:
            logger.error(
                "Failed to read CSV file '%s': %s",
                file_path,
                exc,
            )
            return []

        candidates: list[RawCandidate] = []
        source_name = file_path.name

        for _, row in df.iterrows():
            try:
                candidate = self._row_to_candidate(
                    row=row,
                    source_name=source_name,
                )
                candidates.append(candidate)

            except Exception as exc:
                logger.warning(
                    "Skipping row due to error: %s",
                    exc,
                )
                continue

        logger.info(
            "Parsed %d candidates from %s",
            len(candidates),
            file_path.name,
        )

        return candidates

    # ======================================================
    # Private Helpers
    # ======================================================

    def _safe_get(
        self,
        row: pd.Series,
        column: str,
    ) -> str | None:
        """
        Safely extract a string value from a DataFrame row.

        Returns None for missing columns, NaN values,
        and empty strings.
        """

        if column not in row.index:
            return None

        value = row[column]

        if pd.isna(value):
            return None

        value_str = str(value).strip()

        if not value_str or value_str.lower() == "nan":
            return None

        return value_str

    def _row_to_candidate(
        self,
        row: pd.Series,
        source_name: str,
    ) -> RawCandidate:
        """
        Convert a single CSV row into a RawCandidate.
        """

        candidate_id = self._safe_get(row, "candidate_id")
        full_name = self._safe_get(row, "full_name")
        email = self._safe_get(row, "email")
        phone = self._safe_get(row, "phone")
        company = self._safe_get(row, "current_company")
        title = self._safe_get(row, "title")
        location = self._safe_get(row, "location")

        # Build email list (filter invalid)
        emails: list[str] = []
        if email and "@" in email and "." in email.split("@")[-1]:
            emails.append(email)

        # Build phone list
        phones: list[str] = []
        if phone:
            phones.append(phone)

        return RawCandidate(
            candidate_id=candidate_id,
            source_file=source_name,
            source_type="recruiter_csv",
            full_name=full_name,
            emails=emails,
            phones=phones,
            location_raw=location,
            current_company=company,
            title=title,
            headline=title,
        )
