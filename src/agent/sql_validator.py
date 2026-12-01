"""Read-only SQL safety validator."""

import re

_FORBIDDEN_KEYWORDS = re.compile(
    r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|TRUNCATE|CREATE|REPLACE|ATTACH|PRAGMA)\b",
    re.IGNORECASE,
)


def validate_readonly_sql(sql: str) -> str:
    """Ensure SQL is a single read-only SELECT/WITH statement."""
    cleaned = sql.strip().rstrip(";").strip()
    if not cleaned:
        raise ValueError("Empty SQL query")
    if ";" in cleaned:
        raise ValueError("Multiple SQL statements are not allowed")
    if not re.match(r"^(SELECT|WITH)\b", cleaned, re.IGNORECASE):
        raise ValueError("Only SELECT or WITH queries are permitted")
    if _FORBIDDEN_KEYWORDS.search(cleaned):
        raise ValueError("Forbidden write/DDL keyword detected in SQL")
    return cleaned
