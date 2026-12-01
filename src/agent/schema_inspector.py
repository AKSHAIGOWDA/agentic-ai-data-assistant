"""Database schema introspection tool for the AI Data Agent."""

import sqlite3
from typing import Dict, List


def inspect_schema(conn: sqlite3.Connection) -> Dict[str, List[Dict[str, str]]]:
    """Return {table_name: [{column, type}, ...]} for all user tables."""
    tables = [
        r[0]
        for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
    ]
    schema: Dict[str, List[Dict[str, str]]] = {}
    for tbl in tables:
        cols = conn.execute(f"PRAGMA table_info({tbl})").fetchall()
        schema[tbl] = [{"column": c[1], "type": c[2]} for c in cols]
    return schema
