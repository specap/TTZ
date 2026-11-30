from pathlib import Path


def write_text_file(filepath: str, content: str) -> None:

    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
