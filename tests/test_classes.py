"""Graph classes made explicit in mapping/classes.csv (D-41)."""

import csv
import unittest

from src.scripts.common.raw_writer import REPO_ROOT


def table(name):
    with open(REPO_ROOT / "mapping" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class ClassesTest(unittest.TestCase):
    def test_decided_classes_have_labels_and_definition(self):
        classes = {r["class"]: r for r in table("classes.csv")}
        self.assertEqual(set(classes), {"HealthFacility", "Hospital", "MaternityUnit", "DeliveryObservation", "DeliveryMethod",
                                        "City", "Province", "MetropolitanCity", "Region"})
        for r in classes.values():
            self.assertTrue(r["label_en"] and r["label_it"] and r["definition"] and r["reference"], r)
        self.assertEqual(classes["MetropolitanCity"]["subclass_of"], "Province")

    def test_birth_point_name_is_the_common_facility_name(self):
        terms = {r["term"] for r in table("column_dictionary.csv") if r["source_column"] == "PUNTO DI NASCITA"}
        self.assertEqual(terms, {"facilityName"})


if __name__ == "__main__":
    unittest.main()
