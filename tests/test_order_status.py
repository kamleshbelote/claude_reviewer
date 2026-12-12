import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from customer_update import format_customer_update
from logistics import get_verified_estimated_delivery
from order_status import get_order_status


class OrderStatusTests(unittest.TestCase):
    def test_known_order_preserves_response_fields(self):
        result = get_order_status("ORD-1001")
        self.assertEqual(
            result,
            {
                "order_id": "ORD-1001",
                "status": "processing",
                "customer_visible_message": "Your order is being prepared.",
            },
        )
        self.assertEqual(
            set(result),
            {"order_id", "status", "customer_visible_message"},
        )

    def test_second_known_order_keeps_public_fields(self):
        result = get_order_status("ORD-1002")
        self.assertEqual(result["order_id"], "ORD-1002")
        self.assertEqual(result["status"], "shipped")
        self.assertEqual(
            result["customer_visible_message"],
            "Your order is on its way.",
        )
        self.assertEqual(
            set(result),
            {"order_id", "status", "customer_visible_message"},
        )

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


if __name__ == "__main__":
    unittest.main()