import platform
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from ai_workspace.__main__ import main


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "ai_workspace", *args],
        capture_output=True,
        text=True,
        check=False,
    )


def report_for_prefix(prefix: str) -> str:
    output = StringIO()
    with (
        patch.multiple(
            sys, argv=["ai_workspace"], base_prefix="/python", prefix=prefix
        ),
        redirect_stdout(output),
    ):
        main()
    return output.getvalue()


class WorkspaceCliTests(unittest.TestCase):
    def test_reports_the_active_interpreter(self) -> None:
        result = run_cli()

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        environment = "virtual" if sys.prefix != sys.base_prefix else "base"
        self.assertEqual(
            result.stdout.splitlines(),
            [
                f"Python {platform.python_version()} ({environment} environment)",
                sys.executable,
            ],
        )

    def test_reports_base_environment_for_matching_prefixes(self) -> None:
        self.assertIn("(base environment)", report_for_prefix("/python"))

    def test_reports_virtual_environment_for_different_prefixes(self) -> None:
        self.assertIn("(virtual environment)", report_for_prefix("/project/.venv"))

    def test_help_explains_the_command_without_running_it(self) -> None:
        for option in ("-h", "--help"):
            with self.subTest(option=option):
                result = run_cli(option)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, "")
                self.assertIn(
                    "active Python interpreter", " ".join(result.stdout.split())
                )
                self.assertIn("--help", result.stdout)
                self.assertNotIn(sys.executable, result.stdout)

    def test_rejects_unknown_options(self) -> None:
        result = run_cli("--unknown")

        self.assertEqual(result.returncode, 2)
        self.assertIn("--unknown", result.stderr)
        self.assertEqual(result.stdout, "")
