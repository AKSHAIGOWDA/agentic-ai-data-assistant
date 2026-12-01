"""Seed a synthetic analytics warehouse in SQLite for local agent demos & tests."""

import sqlite3


def create_demo_warehouse(db_path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS dim_customers (
            customer_id TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            tier TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS fact_orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT NOT NULL,
            region TEXT NOT NULL,
            status TEXT NOT NULL,
            amount_usd REAL NOT NULL,
            order_date TEXT NOT NULL
        );

        INSERT OR REPLACE INTO dim_customers VALUES
            ('C1', 'Aarav Sharma', 'GOLD'),
            ('C2', 'Meera Nair', 'PLATINUM'),
            ('C3', 'Rohan Verma', 'SILVER');

        INSERT OR REPLACE INTO fact_orders VALUES
            ('O1', 'C1', 'US-EAST', 'COMPLETED', 250.00, '2026-11-01'),
            ('O2', 'C2', 'US-WEST', 'COMPLETED', 400.00, '2026-11-02'),
            ('O3', 'C1', 'US-EAST', 'COMPLETED', 150.00, '2026-11-03'),
            ('O4', 'C3', 'EU-WEST', 'COMPLETED', 300.00, '2026-11-04'),
            ('O5', 'C2', 'AP-SOUTH', 'CANCELLED', 100.00, '2026-11-05');
        """
    )
    conn.commit()
    return conn
