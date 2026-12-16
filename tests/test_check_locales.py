import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_locales.py"


class TestCheckLocales(unittest.TestCase):
    def _run(self, directory):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(directory)],
            capture_output=True,
            text=True,
        )

    def test_identical_files_pass(self):
        with tempfile.TemporaryDirectory() as d:
            dd = Path(d)
            for name in ("en-US.ini", "ru-RU.ini", "zh-CN.ini"):
                (dd / name).write_text(
                    "[EscMenu]\nKey1=Value\n", encoding="utf-8"
                )
            self.assertEqual(self._run(dd).returncode, 0)

    def test_missing_key_fails(self):
        with tempfile.TemporaryDirectory() as d:
            dd = Path(d)
            (dd / "en-US.ini").write_text("[EscMenu]\nKey1=Value\n", encoding="utf-8")
            (dd / "ru-RU.ini").write_text("[EscMenu]\n", encoding="utf-8")
            (dd / "zh-CN.ini").write_text("[EscMenu]\nKey1=Value\n", encoding="utf-8")
            result = self._run(dd)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing", (result.stdout + result.stderr).lower())


if __name__ == "__main__":
    unittest.main()
