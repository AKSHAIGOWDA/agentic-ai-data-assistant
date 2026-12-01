"""Multi-step Agentic AI orchestrator for NL data queries."""

from dataclasses import dataclass
import sqlite3
from typing import Any, Dict, List

from src.agent.schema_inspector import inspect_schema
from src.agent.sql_generator import generate_sql
from src.agent.sql_validator import validate_readonly_sql


@dataclass(frozen=True)
class AgentResponse:
    question: str
    sql: str
    rows: List[Dict[str, Any]]
    summary: str
    steps: List[str]


class DataAssistantAgent:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def ask(self, question: str) -> AgentResponse:
        steps: List[str] = []

        schema = inspect_schema(self.conn)
        steps.append(f"Inspected {len(schema)} tables: {', '.join(schema.keys())}")

        raw_sql = generate_sql(question, schema)
        steps.append("Generated candidate SQL query")

        safe_sql = validate_readonly_sql(raw_sql)
        steps.append("Validated SQL as read-only SELECT/WITH")

        cur = self.conn.execute(safe_sql)
        rows = [dict(r) for r in cur.fetchall()]
        steps.append(f"Executed query and retrieved {len(rows)} row(s)")

        summary = self._summarize(question, rows)
        steps.append("Synthesized natural-language summary")

        return AgentResponse(
            question=question,
            sql=safe_sql,
            rows=rows,
            summary=summary,
            steps=steps,
        )

    @staticmethod
    def _summarize(question: str, rows: List[Dict[str, Any]]) -> str:
        if not rows:
            return f"No records matched your question: '{question}'."
        preview = "; ".join(", ".join(f"{k}={v}" for k, v in row.items()) for row in rows[:5])
        return f"Found {len(rows)} result(s) for '{question}': {preview}."
