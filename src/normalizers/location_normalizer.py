"""
location_normalizer.py

Normalize raw location strings into structured
{city, region, country} with ISO-3166-1 alpha-2 country codes.

Handles formats like:
    - "Bengaluru, India"
    - "Seattle, USA"
    - "London, UK"
    - "Berlin, Germany"
    - "San Francisco, CA, US"
"""

from __future__ import annotations

import logging
from typing import Optional

from src.config import COUNTRY_CODES
from src.models.candidate import LocationModel

logger = logging.getLogger(__name__)


def normalize_location(
    raw_location: Optional[str],
) -> LocationModel:
    """
    Normalize a raw location string.

    Args:
        raw_location:
            Free-text location (e.g., "Bengaluru, India").

    Returns:
        LocationModel with city, region, and ISO-3166 country.
    """

    if not raw_location or not raw_location.strip():
        return LocationModel()

    cleaned = raw_location.strip()

    # -------------------------------------------------------
    # Split on comma
    # -------------------------------------------------------

    parts = [
        part.strip()
        for part in cleaned.split(",")
        if part.strip()
    ]

    city = ""
    region = ""
    country_raw = ""
    country_code = ""

    if len(parts) == 1:
        # Could be just a country or just a city
        token = parts[0].lower()
        if token in COUNTRY_CODES:
            country_code = COUNTRY_CODES[token]
        else:
            city = parts[0]

    elif len(parts) == 2:
        # "City, Country" pattern
        city = parts[0]
        country_raw = parts[1]

    elif len(parts) >= 3:
        # "City, Region, Country"
        city = parts[0]
        region = parts[1]
        country_raw = parts[-1]

    # -------------------------------------------------------
    # Resolve country to ISO code
    # -------------------------------------------------------

    if country_raw and not country_code:
        lookup = country_raw.lower().strip()
        country_code = COUNTRY_CODES.get(lookup, country_raw.upper()[:2])

    return LocationModel(
        city=city,
        region=region,
        country=country_code,
    )
