def to_strict_json(fields: dict, sources: list, domain: str) -> dict:
    """Map fused fields to the required strict JSON output schema.

    Schema:
    {
      "business_summary": {"value": str, "confidence": float, "sources": []},
      "product_lines": {"value": [], "confidence": float, "sources": []},
      "target_industries": {"value": [], "confidence": float, "sources": []},
      "regions": {"value": [], "confidence": float, "sources": []},
      "hiring_focus": {"value": [], "confidence": float, "sources": []},
      "recent_events": {"value": [], "confidence": float, "sources": []},
      "profile_explanation": str
    }
    """

    def field_info(name, default_value):
        f = fields.get(name)
        if not f:
            # Not found: empty values with low confidence
            return {
                "value": default_value,
                "confidence": 0.0,
                "sources": [],
            }

        # List fields
        if isinstance(default_value, list):
            return {
                "value": f.get("values", []),
                "confidence": f.get("confidence", 0.0),
                "sources": f.get("sources", []),
            }
        # Single-value fields
        return {
            "value": f.get("fused_value", ""),
            "confidence": f.get("confidence", 0.0),
            "sources": f.get("sources", []),
        }

    return {
        "business_summary": field_info("business_summary", ""),
        "product_lines": field_info("product_lines", []),
        "target_industries": field_info("target_industries", []),
        "regions": field_info("regions", []),
        "hiring_focus": field_info("hiring_focus", []),
        "recent_events": field_info("recent_events", []),
        # profile_explanation should be provided by synthesis.explanation
        "profile_explanation": "",
    }