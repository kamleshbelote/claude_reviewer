""" A fictional logistics snapshot used by this training project.

This module is not a live API and has no network access. It stores
verified estimated delivery dates for a subset of orders only. It
never calculates or fabricates a date when none was confirmed.
"""

from __future__ import annotations

# Fictional verified estimated only, Missing keys means "no confirmed date"
_VERIFIED_ESTIMATES = {
    "ORD-1042": "2026-12-03",
}

def get_verified_estimated_delivery(order_id: str) -> str | None:
    """Return a confirmed estimated delivery date, or None if unknown.
    
    Only identifiers present in the snapshot have a verified date.
    ORD-1042 has a confirmed estimated, ORD-1051 and ORD-1068 do not.
    """
    if not isinstance(order_id, str):
        raise TypeError("order_id must be a string")
    key = order_id.strip().upper()
    return _VERIFIED_ESTIMATES.get(key)
