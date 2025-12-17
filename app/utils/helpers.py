"""Utility helpers"""
from typing import Any


def ensure_list(x: Any) -> list:
    if x is None:
        return []
    if isinstance(x, list):
        return x
    return [x]
