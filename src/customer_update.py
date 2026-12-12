"""Build a short customer-facing update for a fictional order.

The baseline returns the status message with no delivery promise then
no verified estimate exists. A verified data is shown in readable
form. This file is the subject of the Lesson 38 regression exercise.
"""

from __future__ import annotations

from datetime import date

from logistics import get_verified_estimated_delivery

from order_status import get_order_status

def format_customer_update(order_id: str) -> str:
    """Return a customer facing sentence, or None for an unknow order

    """
    order = get_order_status(order_id)
    if order is None:
        return None

    if order["status"] == "delivered":
        return None

    estimated = get_verified_estimated_delivery(order_id)

    if estimated is None:
        return order["customer_visible_message"]

    parsed =  date.fromisoformat(estimated)
    date_text = f"{parsed.strftime('%B')} {parsed.day}, {parsed.year}"
    return f"{order['customer_visible_message']} Estimated delivery: {date_text}"
