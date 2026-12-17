import csv
import unittest
from pathlib import Path


class ImportChecks(unittest.TestCase):
    def test_aio_files(self):
        files = sorted((Path(__file__).resolve().parents[1] / "aio").glob("*.csv"))
        self.assertEqual(len(files), 10)
        ids = set()
        for i, path in enumerate(files, 1):
            group = f"FHS-{i:02}"
            with self.subTest(file=path.name), path.open(encoding="utf-8-sig", newline="") as source:
                reader = csv.DictReader(source, strict=True)
                self.assertEqual(reader.fieldnames, [
                    "Existing Case ID", "Title", "Precondition", "Step", "Expected Result", "Tags"
                ])
                rows = list(reader)
                self.assertEqual(len(rows), 6)
                for j, row in enumerate(rows, 1):
                    key = row["Existing Case ID"]
                    self.assertNotIn(None, row)
                    self.assertTrue(all(value and value.strip() for value in row.values()), key)
                    self.assertEqual(key, f"{group}-{j:02}")
                    self.assertNotIn(key, ids)
                    self.assertTrue(row["Title"].startswith(f"[{key}] "))
                    self.assertEqual(row["Tags"], group)
                    self.assertNotEqual(row["Step"], row["Expected Result"])
                    ids.add(key)
        self.assertEqual(len(ids), 60)
