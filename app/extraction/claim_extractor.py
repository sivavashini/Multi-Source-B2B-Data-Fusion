def extract_claims(text, source):
    """Extract structured claims from a single source without summarization.

    Returns a dict with keys matching field names. Values may be strings (for
    single-value fields) or lists (for list fields).
    """

    ltext = text.lower()
    claims = {}

    # Strong sources: website and pdf -> business summary, industries, regions, product lines
    if source in ("website", "pdf"):
        # Business summary: take the explicit sentence containing action verbs
        sentences = []
        for sep in [".", "!", "?"]:
            text = text.replace(sep, ".")
        sentences = [s.strip() for s in text.split(".") if s.strip()]
        verbs = (" is ", " are ", " provides ", " offers ", " delivers ", " builds ", " develops ")
        bs_value = ""
        for s in sentences:
            s_l = s.lower()
            if any(v in s_l for v in verbs) and len(s) >= 40:
                bs_value = s
                break
        if bs_value:
            claims["business_summary"] = bs_value

        # Target industries (explicit mentions)
        industry_terms = {
            "manufacturing": "manufacturing",
            "healthcare": "healthcare",
            "finance": "finance",
            "financial": "finance",
            "retail": "retail",
            "logistics": "logistics",
            "technology": "technology",
            "telecom": "telecom",
        }
        inds = [label for term, label in industry_terms.items() if term in ltext]
        if inds:
            claims["target_industries"] = sorted(set(inds))

        # Regions (explicit tokens only)
        region_map = {
            "united states": "US",
            "usa": "US",
            "u.s.": "US",
            "north america": "North America",
            "europe": "Europe",
            "uk": "UK",
            "united kingdom": "UK",
            "emea": "EMEA",
            "apac": "APAC",
            "asia": "Asia",
            "india": "India",
            "china": "China",
        }
        regs = [label for term, label in region_map.items() if term in ltext]
        if regs:
            claims["regions"] = sorted(set(regs))

        # Product lines: capture named products only (proper nouns following cues)
        import re
        products = set()
        # Patterns: "product <Name>", "platform <Name>", "suite <Name>", "solution <Name>"
        cues = ["product", "platform", "suite", "solution"]
        for cue in cues:
            pattern = rf"{cue}\s+([A-Z][A-Za-z0-9\-]*(?:\s+[A-Z][A-Za-z0-9\-]*)*)"
            for m in re.finditer(pattern, text):
                name = m.group(1).strip()
                # Filter out generic words
                if name.lower() not in cues and len(name) >= 3:
                    products.add(name)
        # Also capture quoted proper names
        for m in re.finditer(r'"([A-Z][A-Za-z0-9\-]*(?:\s+[A-Z][A-Za-z0-9\-]*)*)"', text):
            products.add(m.group(1).strip())
        if products:
            claims["product_lines"] = sorted(products)

    # Job posts -> hiring focus only
    if source == "job_post":
        role_terms = {
            "engineer": "engineering",
            "developer": "engineering",
            "data scientist": "data science",
            "data science": "data science",
            "ml": "machine learning",
            "machine learning": "machine learning",
            "sales": "sales",
            "marketing": "marketing",
            "product manager": "product management",
            "devops": "devops",
        }
        roles = [label for term, label in role_terms.items() if term in ltext]
        if roles:
            claims["hiring_focus"] = sorted(set(roles))

    # News -> recent events only
    if source == "news":
        event_terms = {
            "funding": "funding",
            "acquisition": "acquisition",
            "merger": "merger",
            "expansion": "expansion",
            "partnership": "partnership",
            "ipo": "ipo",
        }
        events = [label for term, label in event_terms.items() if term in ltext]
        if events:
            claims["recent_events"] = sorted(set(events))

    return {"source": source, "claims": claims}
