import platform
import subprocess
import sys
import unittest


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "ai_workspace", *args],
        capture_output=True,
        text=True,
        check=False,
    )


class WorkspaceCliTests(unittest.TestCase):
    def test_reports_the_active_interpreter(self):
        result = run_cli()

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"Python {platform.python_version()}", result.stdout)
        self.assertIn(sys.executable, result.stdout)
        if sys.prefix != sys.base_prefix:
            self.assertIn("virtual environment", result.stdout)
        else:
            self.assertIn("base environment", result.stdout)

    def test_rejects_unknown_options(self):
        result = run_cli("--unknown")

        self.assertEqual(result.returncode, 2)
        self.assertIn("--unknown", result.stderr)
        self.assertEqual(result.stdout, "")
