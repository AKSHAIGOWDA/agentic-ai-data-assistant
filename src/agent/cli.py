"""CLI entrypoint for the Agentic AI Data Assistant."""

import argparse
import json

from src.agent.demo_db import create_demo_warehouse
from src.agent.orchestrator import DataAssistantAgent


def main() -> None:
    parser = argparse.ArgumentParser(description="Ask natural-language questions against analytics data.")
    parser.add_argument("question", help="Natural language question, e.g. 'What is total revenue by region?'")
    args = parser.parse_args()

    conn = create_demo_warehouse(":memory:")
    try:
        agent = DataAssistantAgent(conn)
        res = agent.ask(args.question)
        print(
            json.dumps(
                {
                    "question": res.question,
                    "sql": res.sql,
                    "rows": res.rows,
                    "summary": res.summary,
                    "steps": res.steps,
                },
                indent=2,
            )
        )
    finally:
        conn.close()


if __name__ == "__main__":
    main()
