"""News text loader (placeholder)"""


def load_news(path: str) -> str:
    with open(path, encoding='utf-8') as f:
        return f.read()
