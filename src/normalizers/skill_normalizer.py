"""
skill_normalizer.py

Normalize raw skill names to canonical form.

Uses the SKILL_SYNONYMS map from config.py to merge
variations like "JS", "javascript", "Javascript" into
a single canonical name "JavaScript".

Skills not found in the synonym map are returned with
title-case normalization.
"""

from __future__ import annotations

import logging
from typing import Optional

from src.config import SKILL_SYNONYMS

logger = logging.getLogger(__name__)


def normalize_skill(
    raw_skill: Optional[str],
) -> Optional[str]:
    """
    Normalize a raw skill name to its canonical form.

    Args:
        raw_skill:
            Raw skill name string.

    Returns:
        Canonical skill name, or None if input is empty.
    """

    if not raw_skill or not raw_skill.strip():
        return None

    cleaned = raw_skill.strip()

    # -------------------------------------------------------
    # Lookup in synonym map (case-insensitive)
    # -------------------------------------------------------

    lookup_key = cleaned.lower()

    if lookup_key in SKILL_SYNONYMS:
        return SKILL_SYNONYMS[lookup_key]

    # -------------------------------------------------------
    # Return as-is (preserve original casing for
    # skills not in the synonym map)
    # -------------------------------------------------------

    return cleaned


def normalize_skill_list(
    raw_skills: list[str],
) -> list[str]:
    """
    Normalize a list of skills, removing duplicates.

    Args:
        raw_skills:
            List of raw skill name strings.

    Returns:
        Deduplicated list of canonical skill names.
    """

    seen: set[str] = set()
    result: list[str] = []

    for skill in raw_skills:
        normalized = normalize_skill(skill)

        if normalized is None:
            continue

        lower_key = normalized.lower()

        if lower_key not in seen:
            seen.add(lower_key)
            result.append(normalized)

    return result
