from pathlib import Path


def read_text_file(filepath: str) -> str:

    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Входной файл не найден: {filepath}")
    if not path.is_file():
        raise ValueError(f"Указанный путь не является файлом: {filepath}")

    content = path.read_text(encoding="utf-8")
    if not content.strip():
        raise ValueError("Файл пуст, нечего обрабатывать")
    return content
