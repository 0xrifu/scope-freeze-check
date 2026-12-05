import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scope_freeze_check.py"
EXAMPLE = ROOT / "examples" / "scope-freeze.md"


def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path)], text=True, capture_output=True)


class ScopeFreezeCheckTest(unittest.TestCase):
    def test_example_passes(self):
        result = run(EXAMPLE)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_payout_chain_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            note = Path(tmp) / "scope.md"
            note.write_text(EXAMPLE.read_text().replace("Payout chain: Ethereum\n", ""))
            result = run(note)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Payout chain", result.stdout)

    def test_empty_field_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            note = Path(tmp) / "scope.md"
            note.write_text(EXAMPLE.read_text().replace("Payout chain: Ethereum", "Payout chain:"))
            result = run(note)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Incomplete fields: Payout chain", result.stdout)

    def test_tbd_field_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            note = Path(tmp) / "scope.md"
            note.write_text(EXAMPLE.read_text().replace("Payout asset: USDC", "Payout asset: TBD"))
            result = run(note)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Payout asset", result.stdout)

    def test_tbd_later_field_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            note = Path(tmp) / "scope.md"
            note.write_text(EXAMPLE.read_text().replace("Payout chain: Ethereum", "Payout chain: TBD later"))
            result = run(note)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Payout chain", result.stdout)

    def test_missing_file_is_clean_error(self):
        result = run(ROOT / "does-not-exist.md")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Cannot read", result.stdout)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
