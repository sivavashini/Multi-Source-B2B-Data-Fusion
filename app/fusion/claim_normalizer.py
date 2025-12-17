def normalize(claims):
    mapping = {
        "B2B analytics": "Enterprise analytics"
    }
    return [mapping.get(c, c) for c in claims]
