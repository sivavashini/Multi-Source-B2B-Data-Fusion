def build_explanation(strict_json):
    """Generate a factual explanation that justifies values and confidence.

    The explanation lists fields with evidence, indicates contributing source
    types, and states the resulting confidence score per the rules.
    """
    parts = []

    def fmt_sources(srcs):
        return ",".join(sorted(set(srcs))) if srcs else "none"

    for key in [
        "business_summary",
        "product_lines",
        "target_industries",
        "regions",
        "hiring_focus",
        "recent_events",
    ]:
        field = strict_json.get(key, {})
        sources = field.get("sources", [])
        confidence = field.get("confidence", 0.0)
        if sources or confidence > 0:
            parts.append(
                f"{key}: sources={fmt_sources(sources)}; confidence={confidence:.1f}"
            )

    header = "Evidence-based profile synthesis. "
    rule_note = (
        "Confidence is assigned as 0.4 for single-source, 0.6 for repeats in the same "
        "source type, 0.7 for two different sources, and 1.0 for consistent evidence across "
        "three or more sources."
    )
    return header + "; ".join(parts) + ". " + rule_note
