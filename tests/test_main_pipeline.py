import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from main import run_protocol_integration


class TestMainPipeline(unittest.TestCase):
    def test_run_protocol_integration_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            old_cwd = os.getcwd()
            os.chdir(tmpdir)
            try:
                in_file = Path(tmpdir) / "in.txt"
                out_file = Path(tmpdir) / "out.txt"
                in_file.write_text("Система работы с файлами. Система готова.", encoding="utf-8")

                res = run_protocol_integration(str(in_file), str(out_file), "Система", "Платформа")
                self.assertEqual(res["status"], "PROCESSED")
                self.assertEqual(res["stats"]["replacements"], 2)
                self.assertEqual(
                    out_file.read_text(encoding="utf-8"),
                    "Платформа работы с файлами. Платформа готова.",
                )
            finally:
                os.chdir(old_cwd)


if __name__ == "__main__":
    unittest.main()
