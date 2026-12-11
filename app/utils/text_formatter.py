from pydantic import BaseModel
import os
import json

def format_label(title: str, amount: float) -> str:
    """Caluclate and formatt display label for invoice summary."""
    return json.dumps({"title": title.strip(), "amount": round(amount, 2)})
