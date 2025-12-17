"""Placeholder for confidence scoring"""
from typing import Dict


def estimate_confidence(fused: Dict) -> float:
    """Return a naive confidence score between 0 and 1"""
    sources = fused.get('sources', [])
    if not sources:
        return 0.0
    return min(1.0, 0.5 + 0.1 * len(sources))
