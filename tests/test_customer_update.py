import sys
import unittest
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB_DIR))
sys.path.insert(0, str(LAB_DIR / "src"))

from customer_update import (  # noqa: E402
    format_customer_update,
    get_order_status,
    get_verified_estimated_delivery,
)


class TestCustomerUpdate(unittest.TestCase):
    def test_shipped_order_ord_1042_keeps_public_fields(self):
        result = get_order_status("ORD-1042")
        self.assertEqual(result["order_id"], "ORD-1042")
        self.assertEqual(result["status"], "shipped")
        self.assertEqual(
            set(result),
            {"order_id", "status", "customer_visible_message"},
        )
        self.assertNotIn("estimated_delivery", result)
        self.assertEqual(
            get_verified_estimated_delivery("ORD-1042"),
            "2026-12-03",
        )

    def test_order_without_verified_estimate_keeps_three_fields(self):
        result = get_order_status("ORD-1051")
        self.assertEqual(result["order_id"], "ORD-1051")
        self.assertEqual(result["status"], "processing")
        self.assertEqual(
            set(result),
            {"order_id", "status", "customer_visible_message"},
        )
        self.assertIsNone(get_verified_estimated_delivery("ORD-1051"))

    def test_unknown_order_is_not_fabricated(self):
        self.assertIsNone(get_order_status("ORD-9999"))
        self.assertIsNone(get_verified_estimated_delivery("ORD-9999"))
        self.assertIsNone(format_customer_update("ORD-9999"))

    def test_delivered_order_keeps_public_fields(self):
        result = get_order_status("ORD-1068")
        self.assertEqual(result["order_id"], "ORD-1068")
        self.assertEqual(result["status"], "delivered")
        self.assertEqual(
            result["customer_visible_message"],
            "Your order has been delivered.",
        )
        self.assertEqual(
            set(result),
            {"order_id", "status", "customer_visible_message"},
        )
        self.assertIsNone(get_verified_estimated_delivery("ORD-1068"))
        self.assertIsNone(format_customer_update("ORD-1068"))

    def test_shipped_order_format_customer_update_includes_estimate(self):
        result = format_customer_update("ORD-1042")
        self.assertIn("Estimated delivery: December 3, 2026", result)

    def test_order_without_verified_estimate_format_customer_update_returns_message(self):
        result = format_customer_update("ORD-1051")
        self.assertEqual(result, get_order_status("ORD-1051")["customer_visible_message"])

if __name__ == "__main__":
    unittest.main()