"""NL-to-SQL generator supporting optional OpenAI LLM or deterministic planner."""

import os
from typing import Dict, List, Optional


def generate_sql(question: str, schema: Dict[str, List[Dict[str, str]]], api_key: Optional[str] = None) -> str:
    """Generate a read-only SQL query from a natural-language question and schema."""
    key = api_key or os.getenv("OPENAI_API_KEY")
    if key:
        try:
            from openai import OpenAI  # type: ignore

            client = OpenAI(api_key=key)
            prompt = (
                "Given this SQLite schema, return ONLY a single read-only SELECT SQL query "
                f"without markdown fences.\nSchema: {schema}\nQuestion: {question}"
            )
            resp = client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
            )
            content = resp.choices[0].message.content or ""
            return content.strip().removeprefix("```sql").removeprefix("```").removesuffix("```").strip()
        except Exception:
            pass

    return _deterministic_nl_to_sql(question)


def _deterministic_nl_to_sql(question: str) -> str:
    q = question.lower()
    if "revenue" in q and "region" in q:
        return (
            "SELECT region, COUNT(*) AS order_count, ROUND(SUM(amount_usd), 2) AS total_revenue_usd "
            "FROM fact_orders WHERE status != 'CANCELLED' GROUP BY region ORDER BY total_revenue_usd DESC, region ASC"
        )
    if "customer" in q and ("top" in q or "spend" in q or "revenue" in q):
        return (
            "SELECT c.customer_name, c.tier, ROUND(SUM(o.amount_usd), 2) AS total_spent_usd "
            "FROM fact_orders o JOIN dim_customers c ON o.customer_id = c.customer_id "
            "WHERE o.status != 'CANCELLED' GROUP BY c.customer_id, c.customer_name, c.tier "
            "ORDER BY total_spent_usd DESC"
        )
    if "status" in q or "count" in q:
        return "SELECT status, COUNT(*) AS order_count FROM fact_orders GROUP BY status ORDER BY order_count DESC"
    return (
        "SELECT COUNT(*) AS total_orders, ROUND(SUM(amount_usd), 2) AS total_revenue_usd "
        "FROM fact_orders WHERE status != 'CANCELLED'"
    )
