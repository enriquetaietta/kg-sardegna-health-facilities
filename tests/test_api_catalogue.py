"""The question catalogue: every query has its texts in Italian and English."""

import re
import tempfile
import unittest
from pathlib import Path

from src.api import catalogue
from src.scripts.validation import validate

LANGUAGES = {"it", "en"}


class CatalogueTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = validate.data_graph()
        cls.questions = catalogue.questions()

    def test_every_query_has_texts_in_both_languages(self):
        self.assertEqual(list(self.questions), sorted(p.stem for p in catalogue.QUERIES.glob("*.rq")))
        for name, entry in self.questions.items():
            texts = [entry["question"], *(c["label"] for c in entry["columns"]), *entry["values"].values()]
            for text in texts:
                self.assertEqual(set(text), LANGUAGES, name)
                self.assertTrue(all(text.values()), name)

    def test_columns_are_variables_of_the_query(self):
        for name, entry in self.questions.items():
            variables = {str(v) for v in self.graph.query(entry["query"]).vars}
            self.assertLessEqual({c["var"] for c in entry["columns"]}, variables, name)

    def test_computed_values_are_translated(self):
        for name, entry in self.questions.items():
            # both branches of IF(..., "a", "b"), also the one the current data never reach
            computed = {v for pair in re.findall(r'IF\(.*?"([^"]+)",\s*"([^"]+)"\)', entry["query"]) for v in pair}
            for row in self.graph.query(entry["query"]):
                values = row.asdict()
                computed |= {str(values[k]) for k in ("proximity", "rank") if k in values}
            self.assertEqual(set(entry["values"]), computed, name)

    def test_a_query_without_texts_is_an_error(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "x.rq").write_text("SELECT * WHERE {}")
            with self.assertRaisesRegex(ValueError, "x.rq"):
                catalogue.questions(Path(folder))


if __name__ == "__main__":
    unittest.main()
