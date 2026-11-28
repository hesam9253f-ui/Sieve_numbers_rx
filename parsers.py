"""parsers.py — نرمال‌سازی ارقام و پارس ورودی"""
import re

_DIGIT_MAP = {
    "۰": "0", "۱": "1", "۲": "2", "۳": "3", "۴": "4",
    "۵": "5", "۶": "6", "۷": "7", "۸": "8", "۹": "9",
    "٠": "0", "١": "1", "٢": "2", "٣": "3", "٤": "4",
    "٥": "5", "٦": "6", "٧": "7", "٨": "8", "٩": "9",
}

def normalize_digits(text: str) -> str:
    if not text:
        return ""
    for fa, en in _DIGIT_MAP.items():
        text = text.replace(fa, en)
    text = text.replace("ي", "ی").replace("ك", "ک")
    return text.strip()

def parse_range_input(text: str):
    text = normalize_digits(text)
    text = text.replace("تا", "_").replace("تا", "_")
    text = re.sub(r"\s+", " ", text).strip()
    m = re.match(r"^\s*(\d+)\s*[_\-,،\.;؛]+\s*(\d+)\s*$", text)
    if m:
        return int(m.group(1)), int(m.group(2))
    parts = text.split()
    if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
        return int(parts[0]), int(parts[1])
    if text.isdigit():
        n = int(text)
        if n >= 1:
            return 1, n
    return None

def validate_range(start: int, end: int):
    import config
    if start < config.MIN_RANGE:
        return False, f"شروع محدوده نباید کمتر از {config.MIN_RANGE} باشد."
    if end < config.MIN_RANGE:
        return False, f"پایان محدوده نباید کمتر از {config.MIN_RANGE} باشد."
    if start > end:
        return False, "عدد شروع نباید بزرگ‌تر از عدد پایان باشد."
    if end > config.MAX_RANGE_END:
        return False, f"عدد پایان نباید بیشتر از {config.MAX_RANGE_END} باشد."
    if (end - start + 1) > config.MAX_RANGE_SIZE:
        return False, f"حجم محدوده نباید بیشتر از {config.MAX_RANGE_SIZE} عدد باشد."
    return True, ""

def parse_number(text: str):
    text = normalize_digits(text).strip()
    if text.isdigit():
        return int(text)
    m = re.match(r"^(\d+)[,،\.]?(\d+)$", text)
    if m:
        return int(m.group(1) + m.group(2))
    return None
