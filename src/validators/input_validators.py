"""Input validation utilities."""

import re


def is_valid_email(email: str) -> bool:
    """Check if a string is a valid email address (basic regex)."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Check if a string is a valid URL (basic regex)."""
    pattern = r"^https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements:
        - At least 8 characters
        - At least one uppercase letter
        - At least one lowercase letter
        - At least one digit
        - At least one special character
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Check if a string looks like a valid phone number.

    Accepts formats like: +1-555-123-4567, (555) 123-4567, 5551234567
    """
    cleaned = re.sub(r"[\s\-().+]", "", phone)
    return cleaned.isdigit() and 7 <= len(cleaned) <= 15


def is_valid_ipv4(ip: str) -> bool:
    """Check if a string is a valid IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if part != str(num):  # no leading zeros
            return False
    return True
