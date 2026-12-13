import unittest

from domain import analyse, EXAMPLE


class CoverageTests(unittest.TestCase):
    def test_typo_and_url_only_source(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["missing_or_blank"], ["entries", "region"])
        self.assertEqual(
            result["stale"], [{"name": "regions", "possible_match": ["region"]}]
        )
        self.assertEqual(result["absent_at_all_levels"], ["license"])

    def test_duplicate_and_blank(self):
        result = analyse(
            {
                "columns": ["x", "x"],
                "descriptions": [{"name": "x", "description": " "}] * 2,
            }
        )
        for field in (
            "duplicate_columns",
            "duplicate_descriptions",
            "missing_or_blank",
        ):
            self.assertEqual(result[field], ["x"])

    def test_multiple_scopes_retained(self):
        result = analyse(
            {**EXAMPLE, "table": {"source": "other"}, "database": {"license": "A"}}
        )
        self.assertEqual(result["absent_at_all_levels"], [])
        self.assertEqual(set(result["attribution_fields"]["source"]), {"site", "table"})
