import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from file_writer import write_text_file


class TestFileWriter(unittest.TestCase):
    def test_write_file_in_nested_directory(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "nested" / "dir" / "result.txt"
            write_text_file(str(out_path), "Записанный результат")
            self.assertTrue(out_path.exists())
            self.assertEqual(out_path.read_text(encoding="utf-8"), "Записанный результат")

    def test_overwrite_existing_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "result.txt"
            write_text_file(str(out_path), "Первая версия")
            write_text_file(str(out_path), "Вторая версия")
            self.assertEqual(out_path.read_text(encoding="utf-8"), "Вторая версия")


if __name__ == "__main__":
    unittest.main()
