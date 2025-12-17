from collections import defaultdict

STRONG_SOURCES = {"website", "pdf"}
WEAK_SOURCES = {"news", "job_post"}
LIST_FIELDS = {"product_lines", "target_industries", "regions", "hiring_focus", "recent_events"}

def fuse_claims(claim_sets):
    """Aggregate claims across sources and compute per-field confidence.

    Handles both single-value fields (e.g., business_summary) and list fields
    (e.g., product_lines). Returns a dict keyed by field name that includes
    values, sources, and confidence per the rules.
    """

    # Build value -> sources mapping per field
    values_by_field = defaultdict(lambda: defaultdict(list))  # field -> value -> [sources]

    for cs in claim_sets:
        src = cs.get("source")
        for k, v in cs.get("claims", {}).items():
            if isinstance(v, list):
                for item in v:
                    values_by_field[k][item].append(src)
            else:
                values_by_field[k][v].append(src)

    result = {}

    for field, value_map in values_by_field.items():
        counts = {val: len(srcs) for val, srcs in value_map.items()}

        if field in LIST_FIELDS:
            # Confidence based on union of mentions across list items
            all_sources_list = [s for srcs in value_map.values() for s in srcs]
            total_evidence = len(all_sources_list)
            distinct_types = set(all_sources_list)
            distinct_type_count = len(distinct_types)

            if total_evidence == 1:
                conf = 0.4
            elif total_evidence >= 2 and distinct_type_count == 1:
                conf = 0.6
            elif distinct_type_count == 2:
                conf = 0.7
            elif distinct_type_count >= 3:
                conf = 1.0
            else:
                conf = 0.0

            result[field] = {
                "values": list(value_map.keys()),
                "sources": sorted(distinct_types),
                "confidence": conf,
            }
        else:
            # Single-value fields: choose value with max agreement
            top_value = None
            top_count = -1
            for val, cnt in counts.items():
                if cnt > top_count:
                    top_value, top_count = val, cnt

            supporting_sources = value_map.get(top_value, [])
            total_evidence = len(supporting_sources)
            distinct_types = set(supporting_sources)
            distinct_type_count = len(distinct_types)

            if total_evidence == 1:
                conf = 0.4
            elif total_evidence >= 2 and distinct_type_count == 1:
                conf = 0.6
            elif distinct_type_count == 2:
                conf = 0.7
            elif distinct_type_count >= 3:
                conf = 1.0
            else:
                conf = 0.0

            result[field] = {
                "fused_value": top_value,
                "values": list(value_map.keys()),
                "sources": supporting_sources,
                "confidence": conf,
            }

    return result
