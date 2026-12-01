# Agentic AI Data Assistant

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agentic AI](https://img.shields.io/badge/Agentic_AI-NL2SQL-10A37F?style=flat-square&logo=openai&logoColor=white)](https://github.com/AKSHAIGOWDA/agentic-ai-data-assistant)
[![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org/)

An **Agentic AI Data Assistant** that translates natural-language analytics questions into safe, read-only SQL queries, executes them against a warehouse database, and synthesizes structured business summaries.

---

## Architecture

```text
User Question ("What is total revenue by region?")
        │
        ▼  [Step 1: Schema Inspector Tool]
Introspect Tables & Columns (fact_orders, dim_customers)
        │
        ▼  [Step 2: SQL Generator Tool]
LLM Provider (OpenAI-compatible) OR Deterministic NL2SQL Planner
        │
        ▼  [Step 3: Read-Only SQL Guard]
Block DML/DDL (DROP, DELETE, UPDATE, INSERT, multi-statement)
        │
        ▼  [Step 4: Query Executor & Response Synthesizer]
Execute SQL → Format Tabular Results & Natural Language Summary
```

---

## Folder Structure

```text
agentic-ai-data-assistant/
├── src/
│   └── agent/
│       ├── __init__.py
│       ├── demo_db.py           # Seeds synthetic analytics warehouse for local runs
│       ├── schema_inspector.py  # Database schema introspection tool
│       ├── sql_generator.py     # LLM + deterministic NL-to-SQL generator
│       ├── sql_validator.py     # Read-only SQL safety guard
│       ├── orchestrator.py      # Multi-step agent loop with trace logging
│       └── cli.py               # Interactive/one-shot CLI
├── tests/
│   └── test_agent.py            # Safety guard, NL2SQL & agent orchestration tests
├── requirements.txt
└── README.md
```

---

## Quick Start & Testing

```bash
python -m src.agent.cli "What is total revenue by region?"
python -m unittest discover -s tests -v
```
