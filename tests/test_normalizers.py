"""
test_normalizers.py

Unit tests for all normalizer modules.
"""

from src.normalizers.phone_normalizer import normalize_phone
from src.normalizers.date_normalizer import normalize_date
from src.normalizers.location_normalizer import normalize_location
from src.normalizers.skill_normalizer import normalize_skill, normalize_skill_list


# ==========================================================
# Phone Normalizer
# ==========================================================

class TestPhoneNormalizer:
    """Tests for phone E.164 normalization."""

    def test_indian_phone_with_prefix(self):
        result = normalize_phone("+91 9876543210")
        assert result == "+919876543210"

    def test_indian_phone_with_dash_prefix(self):
        result = normalize_phone("+91-9876543210")
        assert result == "+919876543210"

    def test_bare_10_digit_indian(self):
        result = normalize_phone("9876543210")
        assert result is not None
        assert result.startswith("+91")

    def test_too_short_phone(self):
        result = normalize_phone("12345")
        assert result is None

    def test_alphabetic_phone(self):
        result = normalize_phone("abcdefgh")
        assert result is None

    def test_none_input(self):
        result = normalize_phone(None)
        assert result is None

    def test_empty_string(self):
        result = normalize_phone("")
        assert result is None

    def test_parenthesized_format(self):
        result = normalize_phone("(61849) 59310")
        # Should normalize or return None for invalid
        assert result is None or result.startswith("+")


# ==========================================================
# Date Normalizer
# ==========================================================

class TestDateNormalizer:
    """Tests for date YYYY-MM normalization."""

    def test_bare_year(self):
        assert normalize_date("2023") == "2023-01"

    def test_yyyy_mm_passthrough(self):
        assert normalize_date("2023-06") == "2023-06"

    def test_month_year_string(self):
        result = normalize_date("January 2023")
        assert result == "2023-01"

    def test_present_token(self):
        assert normalize_date("Present") == "Present"

    def test_current_token(self):
        assert normalize_date("Current") == "Present"

    def test_none_input(self):
        assert normalize_date(None) is None

    def test_empty_string(self):
        assert normalize_date("") is None


# ==========================================================
# Location Normalizer
# ==========================================================

class TestLocationNormalizer:
    """Tests for location ISO-3166 normalization."""

    def test_city_country(self):
        loc = normalize_location("Bengaluru, India")
        assert loc.city == "Bengaluru"
        assert loc.country == "IN"

    def test_usa_location(self):
        loc = normalize_location("Seattle, USA")
        assert loc.city == "Seattle"
        assert loc.country == "US"

    def test_uk_location(self):
        loc = normalize_location("London, UK")
        assert loc.city == "London"
        assert loc.country == "GB"

    def test_germany_location(self):
        loc = normalize_location("Berlin, Germany")
        assert loc.city == "Berlin"
        assert loc.country == "DE"

    def test_three_parts(self):
        loc = normalize_location("San Francisco, CA, US")
        assert loc.city == "San Francisco"
        assert loc.region == "CA"
        assert loc.country == "US"

    def test_none_input(self):
        loc = normalize_location(None)
        assert loc.city == ""
        assert loc.country == ""

    def test_empty_string(self):
        loc = normalize_location("")
        assert loc.city == ""


# ==========================================================
# Skill Normalizer
# ==========================================================

class TestSkillNormalizer:
    """Tests for skill canonical normalization."""

    def test_known_synonym(self):
        assert normalize_skill("js") == "JavaScript"

    def test_case_insensitive(self):
        assert normalize_skill("PYTHON3") == "Python"

    def test_unknown_skill_passthrough(self):
        assert normalize_skill("ReportLab") == "ReportLab"

    def test_none_input(self):
        assert normalize_skill(None) is None

    def test_empty_string(self):
        assert normalize_skill("") is None

    def test_list_deduplication(self):
        result = normalize_skill_list(["js", "JavaScript", "JS"])
        assert len(result) == 1
        assert result[0] == "JavaScript"

    def test_list_mixed(self):
        result = normalize_skill_list(["Python", "py", "Docker", "k8s"])
        assert "Python" in result
        assert "Docker" in result
        assert "Kubernetes" in result
        assert len(result) == 3  # Python, Docker, Kubernetes
