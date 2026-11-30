import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from file_reader import read_text_file


class TestFileReader(unittest.TestCase):
    def test_read_existing_utf8_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "sample.txt"
            file_path.write_text("Тест чтения UTF-8", encoding="utf-8")
            result = read_text_file(str(file_path))
            self.assertEqual(result, "Тест чтения UTF-8")

    def test_read_empty_file_raises_value_error(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "empty.txt"
            file_path.write_text("", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_text_file(str(file_path))

    def test_read_missing_file_raises_error(self):
        with self.assertRaises(FileNotFoundError):
            read_text_file("non_existent_file_12345.txt")


if __name__ == "__main__":
    unittest.main()
