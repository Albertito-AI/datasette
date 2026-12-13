"""Compare a metadata inventory to a table schema. See docs/metadata.rst."""

from collections import Counter
from difflib import get_close_matches

DESCRIPTION = (
    "Find gaps and stale fields in a Datasette table's metadata. Supply actual "
    "column names, table descriptions and optional attribution at each level."
)
NAME = {"type": "string", "minLength": 1, "maxLength": 96}
TEXT = {"type": "string", "maxLength": 500}
ATTRIBUTION = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        key: TEXT for key in ["source", "source_url", "license", "license_url"]
    },
}
SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "columns": {"type": "array", "minItems": 1, "maxItems": 64, "items": NAME},
        "descriptions": {
            "type": "array",
            "maxItems": 64,
            "items": {
                "type": "object",
                "properties": {"name": NAME, "description": TEXT},
                "required": ["name", "description"],
                "additionalProperties": False,
            },
        },
        "site": ATTRIBUTION,
        "database": ATTRIBUTION,
        "table": ATTRIBUTION,
    },
    "required": ["columns", "descriptions"],
}
EXAMPLE = {
    "columns": ["id", "region", "entries"],
    "descriptions": [
        {"name": "id", "description": "Unique row number"},
        {"name": "regions", "description": "Grouping by area"},
    ],
    "site": {"source_url": "https://example.org/data"},
}


def analyse(data: dict) -> dict:
    columns = Counter(data["columns"])
    notes = data["descriptions"]
    counts = Counter(entry["name"] for entry in notes)
    explained = {x["name"] for x in notes if x["description"].strip()}
    missing = sorted(columns.keys() - explained)
    stale = sorted(counts.keys() - columns.keys())
    attribution = {}
    for field in ("source", "license"):
        levels = {}
        for level in ("site", "database", "table"):
            obj = data.get(level, {})
            fields = [k for k in (field, field + "_url") if obj.get(k, "").strip()]
            if fields:
                levels[level] = fields
        attribution[field] = levels
    return {
        "missing_or_blank": missing,
        "duplicate_columns": sorted(k for k in columns if columns[k] > 1),
        "duplicate_descriptions": sorted(k for k in counts if counts[k] > 1),
        "stale": [
            {"name": name, "possible_match": get_close_matches(name, missing, n=1)}
            for name in stale
        ],
        "attribution_fields": attribution,
        "absent_at_all_levels": [
            key for key, levels in attribution.items() if not levels
        ],
        "review": "Confirm each possible rename before editing columns. "
        "Attribution is optional. Check applicability and links separately.",
    }
