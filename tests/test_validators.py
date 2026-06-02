"""Tests for the input validators module."""

from src.validators.input_validators import (
    is_strong_password,
    is_valid_email,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
)


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_empty(self):
        assert is_valid_email("") is False

    def test_special_chars(self):
        assert is_valid_email("user+tag@example.com") is True


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_ftp_scheme(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty(self):
        assert is_valid_url("") is False


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Aa1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("str0ng!pass") is False

    def test_no_lowercase(self):
        assert is_strong_password("STR0NG!PASS") is False

    def test_no_digit(self):
        assert is_strong_password("Strong!Pass") is False

    def test_no_special(self):
        assert is_strong_password("Str0ngPass1") is False

    def test_exactly_eight(self):
        assert is_strong_password("Aa1!aaaa") is True


class TestIsValidPhone:
    def test_plain_digits(self):
        assert is_valid_phone("5551234567") is True

    def test_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_with_country_code(self):
        assert is_valid_phone("+1-555-123-4567") is True

    def test_with_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_too_short(self):
        assert is_valid_phone("123") is False

    def test_too_long(self):
        assert is_valid_phone("1234567890123456") is False

    def test_letters(self):
        assert is_valid_phone("555-abc-1234") is False


class TestIsValidIpv4:
    def test_valid(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_all_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_max_values(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_valid_ipv4("256.1.1.1") is False

    def test_too_few_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_too_many_octets(self):
        assert is_valid_ipv4("192.168.1.1.1") is False

    def test_leading_zeros(self):
        assert is_valid_ipv4("192.168.01.1") is False

    def test_non_numeric(self):
        assert is_valid_ipv4("abc.def.ghi.jkl") is False

    def test_empty(self):
        assert is_valid_ipv4("") is False
