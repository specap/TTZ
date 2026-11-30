from file_reader import read_text_file
from file_processor import find_and_replace
from file_writer import write_text_file


def run_basic_integration(input_path: str, output_path: str, target: str, replacement: str) -> bool:
    try:

        raw_text = read_text_file(input_path)

        new_text, replacements_count = find_and_replace(raw_text, target, replacement)

        write_text_file(output_path, new_text)

        print(f"Успешно! Выполнено замен: {replacements_count}. Результат в {output_path}")
        return True
    except (FileNotFoundError, ValueError) as e:
        print(f"[Ошибка интеграции]: {e}")
        return False


if __name__ == "__main__":
    write_text_file("sample_input.txt", "Привет, мир! Этот мир полон кода.")
    run_basic_integration("sample_input.txt", "sample_output.txt", "мир", "Python")