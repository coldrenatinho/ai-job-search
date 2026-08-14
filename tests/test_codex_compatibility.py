import subprocess
import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
CHECKER = REPO_ROOT / "tools" / "check_codex_compatibility.py"


class CodexCompatibilityTests(unittest.TestCase):
    def test_codex_entrypoints_and_adapters_are_complete(self):
        result = subprocess.run(
            [sys.executable, str(CHECKER)],
            capture_output=True,
            text=True,
            cwd=REPO_ROOT,
        )

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("check_codex_compatibility: OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
