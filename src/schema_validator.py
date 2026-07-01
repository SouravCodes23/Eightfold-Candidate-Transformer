"""
schema_validator.py

Validate projected output against the runtime config schema.

Checks:
    - Required fields are present and non-null.
    - Field types match the declared type.
    - Produces a list of validation errors (does not crash).
"""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class ValidationError:
    """A single validation failure."""

    def __init__(
        self,
        candidate_id: str,
        field: str,
        message: str,
    ) -> None:
        self.candidate_id = candidate_id
        self.field = field
        self.message = message

    def __repr__(self) -> str:
        return (
            f"ValidationError("
            f"candidate='{self.candidate_id}', "
            f"field='{self.field}', "
            f"msg='{self.message}')"
        )


# Type checking map
_TYPE_VALIDATORS: dict[str, type | tuple] = {
    "string": str,
    "number": (int, float),
    "boolean": bool,
    "object": dict,
}


def validate_projected(
    projected: dict[str, Any],
    config: dict[str, Any],
) -> list[ValidationError]:
    """
    Validate a single projected profile against the config.

    Args:
        projected:
            The projected candidate dictionary.

        config:
            The projection config.

    Returns:
        List of ValidationError objects (empty if valid).
    """

    errors: list[ValidationError] = []
    candidate_id = projected.get(
        "candidate_id",
        projected.get("full_name", "unknown"),
    )

    fields = config.get("fields", [])

    for field_spec in fields:
        path = field_spec["path"]
        required = field_spec.get("required", False)
        declared_type = field_spec.get("type", "string")

        value = projected.get(path)

        # -------------------------------------------------------
        # Required check
        # -------------------------------------------------------

        if required and value is None:
            errors.append(
                ValidationError(
                    candidate_id=str(candidate_id),
                    field=path,
                    message="Required field is missing or null.",
                )
            )
            continue

        # -------------------------------------------------------
        # Type check (skip None values)
        # -------------------------------------------------------

        if value is not None:
            if declared_type.endswith("[]"):
                # Array type
                if not isinstance(value, list):
                    errors.append(
                        ValidationError(
                            candidate_id=str(candidate_id),
                            field=path,
                            message=(
                                f"Expected array type '{declared_type}', "
                                f"got {type(value).__name__}."
                            ),
                        )
                    )
            else:
                expected = _TYPE_VALIDATORS.get(declared_type)
                if expected and not isinstance(value, expected):
                    errors.append(
                        ValidationError(
                            candidate_id=str(candidate_id),
                            field=path,
                            message=(
                                f"Expected type '{declared_type}', "
                                f"got {type(value).__name__}."
                            ),
                        )
                    )

    return errors


def validate_all(
    projected_profiles: list[dict[str, Any]],
    config: dict[str, Any],
) -> list[ValidationError]:
    """
    Validate all projected profiles.

    Args:
        projected_profiles:
            List of projected candidate dictionaries.

        config:
            The projection config.

    Returns:
        Combined list of all validation errors.
    """

    all_errors: list[ValidationError] = []

    for profile in projected_profiles:
        errors = validate_projected(profile, config)
        all_errors.extend(errors)

    if all_errors:
        logger.warning(
            "Schema validation found %d error(s).",
            len(all_errors),
        )
    else:
        logger.info(
            "Schema validation passed for all %d profiles.",
            len(projected_profiles),
        )

    return all_errors
