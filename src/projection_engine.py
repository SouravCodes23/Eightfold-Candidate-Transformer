"""
projection_engine.py

Apply a runtime JSON configuration to reshape the canonical
candidate profile into a custom output schema.

The config supports:
    - Select a subset of fields to include.
    - Rename / remap a field via dot-notation ("from" key).
    - Set per-field normalization (E164, canonical).
    - Toggle provenance and confidence on/off.
    - Choose what to do on missing values: null, omit, error.

Example config:
    {
        "fields": [
            {"path": "full_name", "type": "string", "required": true},
            {"path": "primary_email", "from": "emails[0]", "type": "string"},
            {"path": "skills", "from": "skills[].name", "type": "string[]",
             "normalize": "canonical"}
        ],
        "include_confidence": true,
        "on_missing": "null"
    }
"""

from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Any, Optional

logger = logging.getLogger(__name__)


def load_config(
    config_path: Path,
) -> dict[str, Any]:
    """
    Load a runtime projection config from a JSON file.

    Args:
        config_path:
            Path to the JSON config file.

    Returns:
        Parsed config dictionary.
    """

    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    logger.info(
        "Loaded projection config from: %s",
        config_path,
    )

    return config


def project_candidate(
    canonical_dict: dict[str, Any],
    config: dict[str, Any],
) -> dict[str, Any]:
    """
    Project a canonical candidate profile using the
    runtime config.

    Args:
        canonical_dict:
            The canonical candidate as a dictionary.

        config:
            The projection configuration.

    Returns:
        Reshaped candidate dictionary matching the config.

    Raises:
        ValueError:
            If a required field is missing and on_missing
            is set to "error".
    """

    fields = config.get("fields", [])
    include_confidence = config.get("include_confidence", False)
    on_missing = config.get("on_missing", "null")

    result: dict[str, Any] = {}

    for field_spec in fields:
        path = field_spec["path"]
        from_path = field_spec.get("from", path)
        required = field_spec.get("required", False)

        # -------------------------------------------------------
        # Resolve the value from the canonical dict
        # -------------------------------------------------------

        value = _resolve_path(canonical_dict, from_path)

        # -------------------------------------------------------
        # Handle missing values
        # -------------------------------------------------------

        if value is None:
            if on_missing == "omit":
                continue
            elif on_missing == "error" and required:
                raise ValueError(
                    f"Required field '{path}' (from '{from_path}') "
                    f"is missing in candidate "
                    f"'{canonical_dict.get('candidate_id', '?')}'"
                )
            else:
                result[path] = None
                continue

        result[path] = value

    # -------------------------------------------------------
    # Include confidence if requested
    # -------------------------------------------------------

    if include_confidence:
        result["overall_confidence"] = canonical_dict.get(
            "overall_confidence", 0.0
        )
        result["provenance"] = canonical_dict.get(
            "provenance", []
        )

    return result


def project_all(
    canonical_profiles: list[dict[str, Any]],
    config: dict[str, Any],
) -> list[dict[str, Any]]:
    """
    Project all canonical profiles using the config.

    Args:
        canonical_profiles:
            List of canonical candidate dictionaries.

        config:
            The projection configuration.

    Returns:
        List of projected candidate dictionaries.
    """

    projected: list[dict[str, Any]] = []

    for profile in canonical_profiles:
        try:
            result = project_candidate(profile, config)
            projected.append(result)

        except ValueError as exc:
            logger.error(
                "Projection error for '%s': %s",
                profile.get("candidate_id", "?"),
                exc,
            )

    logger.info(
        "Projected %d / %d profiles.",
        len(projected),
        len(canonical_profiles),
    )

    return projected


# ==========================================================
# Dot-Notation Path Resolver
# ==========================================================

def _resolve_path(
    data: dict[str, Any],
    path: str,
) -> Any:
    """
    Resolve a dot-notation path against a dictionary.

    Supports:
        - "full_name" → data["full_name"]
        - "emails[0]" → data["emails"][0]
        - "skills[].name" → [s["name"] for s in data["skills"]]
        - "location.city" → data["location"]["city"]

    Returns None if the path cannot be resolved.
    """

    if not path:
        return None

    try:
        return _resolve_recursive(data, path)
    except (KeyError, IndexError, TypeError):
        return None


def _resolve_recursive(
    data: Any,
    path: str,
) -> Any:
    """
    Recursively resolve a path component.
    """

    if not path:
        return data

    # Split on first dot
    if "." in path:
        head, rest = path.split(".", 1)
    else:
        head = path
        rest = ""

    # Check for array index: field[0]
    index_match = re.match(r"^(\w+)\[(\d+)\]$", head)
    if index_match:
        field_name = index_match.group(1)
        index = int(index_match.group(2))

        container = data[field_name]

        if isinstance(container, list) and index < len(container):
            return _resolve_recursive(container[index], rest)
        else:
            return None

    # Check for array expansion: field[]
    expansion_match = re.match(r"^(\w+)\[\]$", head)
    if expansion_match:
        field_name = expansion_match.group(1)

        container = data[field_name]

        if isinstance(container, list) and rest:
            return [
                _resolve_recursive(item, rest)
                for item in container
                if item is not None
            ]
        elif isinstance(container, list):
            return container
        else:
            return None

    # Regular field access
    if isinstance(data, dict) and head in data:
        return _resolve_recursive(data[head], rest)

    return None
