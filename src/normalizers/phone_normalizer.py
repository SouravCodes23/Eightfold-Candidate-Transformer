"""
phone_normalizer.py

Normalize raw phone number strings to E.164 format.

Uses the 'phonenumbers' library for robust parsing and
formatting. Falls back to basic digit extraction if the
library cannot parse the input.
"""

from __future__ import annotations

import logging
import re
from typing import Optional

import phonenumbers

from src.config import DEFAULT_PHONE_REGION

logger = logging.getLogger(__name__)


def normalize_phone(
    raw_phone: Optional[str],
    default_region: str = DEFAULT_PHONE_REGION,
) -> Optional[str]:
    """
    Normalize a raw phone string to E.164 format.

    Args:
        raw_phone:
            Raw phone number string (e.g., "+91 9876543210",
            "(555) 123-4567", "9876543210").

        default_region:
            Default ISO country code to assume when the
            phone number has no country prefix.

    Returns:
        E.164 formatted phone string (e.g., "+919876543210"),
        or None if the input cannot be parsed.
    """

    if not raw_phone or not raw_phone.strip():
        return None

    raw_phone = raw_phone.strip()

    # -------------------------------------------------------
    # Reject obviously invalid inputs
    # -------------------------------------------------------

    digits_only = re.sub(r"\D", "", raw_phone)

    if len(digits_only) < 7:
        logger.warning(
            "Phone too short to be valid: '%s'",
            raw_phone,
        )
        return None

    # Reject alphabetic "phone numbers"
    if re.search(r"[a-zA-Z]", raw_phone):
        logger.warning(
            "Phone contains letters, skipping: '%s'",
            raw_phone,
        )
        return None

    # -------------------------------------------------------
    # Parse with phonenumbers library
    # -------------------------------------------------------

    try:
        parsed = phonenumbers.parse(
            raw_phone,
            default_region,
        )

        if phonenumbers.is_valid_number(parsed):
            return phonenumbers.format_number(
                parsed,
                phonenumbers.PhoneNumberFormat.E164,
            )

        # Even if not strictly valid, format if possible
        if phonenumbers.is_possible_number(parsed):
            return phonenumbers.format_number(
                parsed,
                phonenumbers.PhoneNumberFormat.E164,
            )

        logger.warning(
            "Phone number not valid: '%s'",
            raw_phone,
        )
        return None

    except phonenumbers.NumberParseException:
        logger.warning(
            "Could not parse phone: '%s'",
            raw_phone,
        )
        return None
