from datetime import date, time
import math
import re


def validate_text(value, label):
    cleaned = str(value).strip()
    if not cleaned:
        raise ValueError(f"{label} cannot be empty.")
    return cleaned


def validate_id(value, prefix):
    cleaned = str(value).strip().upper()
    if not re.fullmatch(rf"{prefix}-\d{{3,}}", cleaned):
        raise ValueError(f"ID must look like {prefix}-101.")
    return cleaned


def validate_mobile(value):
    cleaned = str(value).strip()
    if not re.fullmatch(r"[6-9]\d{9}", cleaned):
        raise ValueError("Mobile must be a 10-digit Indian number starting with 6-9.")
    return cleaned


def validate_email(value):
    cleaned = str(value).strip().lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", cleaned):
        raise ValueError("Enter a valid email address.")
    return cleaned


def validate_date(value):
    cleaned = str(value).strip()
    try:
        parsed = date.fromisoformat(cleaned)
    except ValueError as exc:
        raise ValueError("Date must be valid YYYY-MM-DD.") from exc
    return parsed.isoformat()


def validate_time(value):
    cleaned = str(value).strip()
    try:
        parsed = time.fromisoformat(cleaned)
    except ValueError as exc:
        raise ValueError("Time must be valid 24-hour HH:MM.") from exc
    return parsed.strftime("%H:%M")


def validate_positive_int(value, label):
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a whole number greater than 0.")
    try:
        num = int(str(value).strip())
    except ValueError as exc:
        raise ValueError(f"{label} must be a whole number.") from exc
    if num <= 0:
        raise ValueError(f"{label} must be greater than 0.")
    return num


def validate_positive_float(value, label):
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a number greater than 0.")
    try:
        num = float(str(value).strip())
    except ValueError as exc:
        raise ValueError(f"{label} must be a number.") from exc
    if not math.isfinite(num) or num <= 0:
        raise ValueError(f"{label} must be greater than 0.")
    return num
