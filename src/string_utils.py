"""Small string helpers (KAN-1)."""
import re


def slugify(text: str) -> str:
    """Convert text to a lowercase, hyphen-separated slug."""
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Shorten text to max_length characters, adding suffix if truncated."""
    if len(text) <= max_length:
        return text
    return text[: max(0, max_length - len(suffix))] + suffix
