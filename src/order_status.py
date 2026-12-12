"""A small fictional order-status helper.

The module looks up an order in a fixed in-memory catalog. It exists
so the lesson project is ordinary application code. Delivery estimates
are part of the public response; those live in logistics.py.
"""

from __future__ import annotations

# Fictional catalog only. These records are not real orders.
_ORDERS = {
    "ORD-1001": {
        "order_id": "ORD-1001",
        "status": "processing",
        "customer_visible_message": "Your order is being prepared.",
    },
    "ORD-1002": {
        "order_id": "ORD-1002",
        "status": "shipped",
        "customer_visible_message": "Your order is on its way.",
    },
    "ORD-1042": {
        "order_id": "ORD-1042",
        "status": "shipped",
        "customer_visible_message": "Your order is on its way.",
    },
    "ORD-1051": {
        "order_id": "ORD-1051",
        "status": "processing",
        "customer_visible_message": "Your order is being prepared.",
    },
    "ORD-1068": {
        "order_id": "ORD-1068",
        "status": "delivered",
        "customer_visible_message": "Your order has been delivered.",
    },
}


def get_order_status(order_id: str) -> dict | None:
    """Return the public record for a known fictional order, or None.

    The public response fields are order_id, status, and
    customer_visible_message. Unknown identifiers return None; this
    function never invents a replacement order or a delivery date.
    """
    if not isinstance(order_id, str):
        raise TypeError("order_id must be a string")
    key = order_id.strip().upper()
    record = _ORDERS.get(key)
    if record is None:
        return None
    return {
        "order_id": record["order_id"],
        "status": record["status"],
        "customer_visible_message": record["customer_visible_message"]  
    }
