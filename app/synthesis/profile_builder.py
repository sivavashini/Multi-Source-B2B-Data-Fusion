def build_profile(fields):
    """Return a structured profile without text summarization.

    The profile mirrors fused fields and adds a simple tags list from fused values.
    """
    tags = []
    for f in fields.values():
        if f.get("fused_value"):
            tags.append(f["fused_value"])

    return {
        "fields": fields,
        "short_description": fields.get("business_focus", {}).get("fused_value", ""),
        "tags": tags,
    }
