import re
import unicodedata


def word_count(text: str) -> int:
    """Number of whitespace-separated words."""
    return len(text.split())


def slugify(text: str) -> str:
    """Lowercase ASCII words joined by single hyphens: "Héllo, World!" -> "hello-world"."""
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return "-".join(re.findall(r"[a-z0-9]+", ascii_text.lower()))
