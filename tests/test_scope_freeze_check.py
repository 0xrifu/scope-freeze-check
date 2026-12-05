import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scope_freeze_check.py"
EXAMPLE = ROOT / "examples" / "scope-freeze.md"


def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path)], text=True, capture_output=True)


def test_example_passes():
    result = run(EXAMPLE)
    assert result.returncode == 0, result.stdout + result.stderr


def test_missing_payout_gate_fails(tmp_path):
    note = tmp_path / "scope.md"
    note.write_text(EXAMPLE.read_text().replace("Payout chain: Ethereum\n", ""))
    result = run(note)
    assert result.returncode == 1
    assert "Payout chain" in result.stdout
