"""Text helpers with intentionally small, easy-to-review behavior."""


def normalize_username(value: str) -> str:
    """Return a username in its canonical lowercase representation."""

    return value.lower()


def title_case(value: str) -> str:
    """Capitalize words while collapsing repeated whitespace."""

    return " ".join(part.capitalize() for part in value.split())

def slugify(value: str) -> str:
    """Convert a string into a URL-friendly slug."""
    return "-".join(value.strip().lower().split())