import re

def validate_name(text: str):
    if re.fullmatch(r"[A-Za-z\s]+", text.strip()):
        return text.strip().title()
    return None

def validate_age(text: str):
    if text.isdigit() and 1 <= int(text) <= 120:
        return int(text)
    return None

def validate_gender(text: str):
    allowed = {"male", "female", "other"}
    g = text.lower().strip()
    return g.capitalize() if g in allowed else None

def validate_email(text: str):
    if re.match(r"[^@]+@[^@]+\.[^@]+", text):
        return text
    return None

def validate_mobile(text: str):
    digits = re.sub(r"\D", "", text)
    return digits if len(digits) == 10 else None

def validate_country(text: str):
    return text.strip().title() if text.replace(" ", "").isalpha() else None

def validate_profession(text: str):
    return text.strip().title() if text.replace(" ", "").isalpha() else None
