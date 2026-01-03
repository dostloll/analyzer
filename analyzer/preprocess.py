import re

def clean_text(text: str) -> str:
    """
    Lowercases text and removes special characters
    """
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

