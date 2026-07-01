"""
date_normalizer.py

Normalize raw date strings to YYYY-MM format.

Handles common formats like:
    - "Jan 2023", "January 2023"
    - "2023-01", "2023/01"
    - "2023-01-15" (day is dropped)
    - "2023" (month defaults to "01")
    - "Present", "Current" → "Present"
"""

from __future__ import annotations

import logging
import re
from typing import Optional

from dateutil import parser as dateutil_parser

logger = logging.getLogger(__name__)

# Strings that mean "still employed"
_PRESENT_TOKENS = {
    "present",
    "current",
    "now",
    "ongoing",
    "till date",
    "to date",
}


def normalize_date(
    raw_date: Optional[str],
) -> Optional[str]:
    """
    Normalize a raw date string to YYYY-MM format.

    Args:
        raw_date:
            Raw date string.

    Returns:
        Normalized date string in YYYY-MM format,
        "Present" for current dates,
        or None if the input cannot be parsed.
    """

    if not raw_date or not raw_date.strip():
        return None

    cleaned = raw_date.strip()

    # -------------------------------------------------------
    # Check for "Present" / "Current" tokens
    # -------------------------------------------------------

    if cleaned.lower() in _PRESENT_TOKENS:
        return "Present"

    # -------------------------------------------------------
    # Handle bare year (e.g., "2023")
    # -------------------------------------------------------

    if re.fullmatch(r"\d{4}", cleaned):
        return f"{cleaned}-01"

    # -------------------------------------------------------
    # Handle YYYY-MM already
    # -------------------------------------------------------

    if re.fullmatch(r"\d{4}-\d{2}", cleaned):
        return cleaned

    # -------------------------------------------------------
    # Parse with dateutil
    # -------------------------------------------------------

    try:
        parsed = dateutil_parser.parse(
            cleaned,
            fuzzy=True,
        )
        return parsed.strftime("%Y-%m")

    except (ValueError, OverflowError):
        logger.warning(
            "Could not parse date: '%s'",
            raw_date,
        )
        return None
