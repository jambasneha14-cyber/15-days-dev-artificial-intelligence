"""Read and check the local enquiry records."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "knowledge_base.json"


def validate_knowledge_base(data):
    """Return usable entries or identify the first invalid record."""
    entries = data.get("knowledge_base") if isinstance(data, dict) else None
    if not isinstance(entries, list) or not entries:
        raise ValueError("Expected a non-empty knowledge_base list.")

    ids = set()
    for number, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            raise ValueError(f"Entry {number} must be an object.")
        key = entry.get("id")
        if type(key) is not int or key <= 0 or key in ids:
            raise ValueError(f"Entry {number} needs a unique positive integer ID.")
        ids.add(key)
        for field in ("category", "question", "response"):
            value = entry.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Entry {number} needs a valid {field}.")
        words = entry.get("keywords")
        if not isinstance(words, list) or not all(
            isinstance(word, str) and word.isalpha() for word in words
        ):
            raise ValueError(f"Entry {number} needs a list of single words.")
        if len({word.lower() for word in words}) < 3:
            raise ValueError(f"Entry {number} needs three distinct keywords.")
    return entries


def load_knowledge_base(path=DATA_FILE):
    """Read once at startup, with readable file and syntax errors."""
    try:
        with open(path, encoding="utf-8") as source:
            data = json.load(source)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON at line {error.lineno}.") from error
    except (OSError, UnicodeError) as error:
        raise ValueError(f"Cannot read knowledge base: {error}") from error
    return validate_knowledge_base(data)
