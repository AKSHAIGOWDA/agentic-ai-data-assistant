import unittest

from src.agent.demo_db import create_demo_warehouse
from src.agent.orchestrator import DataAssistantAgent
from src.agent.sql_validator import validate_readonly_sql


class TestAgenticDataAssistant(unittest.TestCase):
    def test_sql_safety_validator_blocks_mutations(self) -> None:
        self.assertEqual(validate_readonly_sql("SELECT * FROM fact_orders;"), "SELECT * FROM fact_orders")
        for bad in [
            "DROP TABLE fact_orders",
            "DELETE FROM fact_orders",
            "SELECT 1; DROP TABLE fact_orders",
            "UPDATE fact_orders SET amount_usd = 0",
        ]:
            with self.assertRaises(ValueError):
                validate_readonly_sql(bad)

    def test_agent_revenue_by_region(self) -> None:
        conn = create_demo_warehouse(":memory:")
        try:
            agent = DataAssistantAgent(conn)
            res = agent.ask("What is total revenue by region?")
            self.assertEqual(len(res.steps), 5)
            self.assertEqual(len(res.rows), 3)
            self.assertEqual(res.rows[0]["region"], "US-EAST")
            self.assertAlmostEqual(res.rows[0]["total_revenue_usd"], 400.0)
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
