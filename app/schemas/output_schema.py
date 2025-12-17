"""Pydantic output schemas"""
from pydantic import BaseModel
from typing import List, Any


class Claim(BaseModel):
    text: str
    text_lower: str


class Profile(BaseModel):
    profile_summary: Any
    confidence: float


class FusionResult(BaseModel):
    representative: Claim
    sources: List[Claim]
    confidence: float
