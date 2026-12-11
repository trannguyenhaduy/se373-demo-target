import json

def format_label(title: str, amount: float) -> str:
    return f"{title.strip()}: {amount:.2f}"
