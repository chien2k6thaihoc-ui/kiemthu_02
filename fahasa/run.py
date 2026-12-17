import argparse
import sys
import unittest
from pathlib import Path

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / "tests"))
from test_site import FahasaTests

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", type=Path, help="Local public HTML snapshots only")
    args = parser.parse_args()
    FahasaTests.html_dir = args.html
    mode = "Snapshot" if args.html else "Website"
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(FahasaTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    skipped = len(result.skipped)
    failed = len(result.failures) + len(result.errors)
    print(f"{mode}: {result.testsRun - skipped - failed} PASS, {failed} FAIL/ERROR, {skipped} SKIP")
    if not result.wasSuccessful():
        sys.exit(1)
    if skipped:
        sys.exit(2)
