import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from file_processor import find_and_replace


class TestFileProcessor(unittest.TestCase):
    def test_replace_multiple_occurrences(self):
        text, count = find_and_replace("Привет, мир! Тест мир.", "мир", "Python")
        self.assertEqual(text, "Привет, Python! Тест Python.")
        self.assertEqual(count, 2)

    def test_replace_no_occurrences(self):
        text, count = find_and_replace("Исходный текст", "отсутствует", "замена")
        self.assertEqual(text, "Исходный текст")
        self.assertEqual(count, 0)

    def test_replace_in_empty_text(self):
        text, count = find_and_replace("", "слово", "замена")
        self.assertEqual(text, "")
        self.assertEqual(count, 0)

    def test_empty_target_raises_value_error(self):
        with self.assertRaises(ValueError):
            find_and_replace("Какой-то текст", "", "замена")


if __name__ == "__main__":
    unittest.main()
