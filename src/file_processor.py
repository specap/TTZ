def find_and_replace(text: str, target: str, replacement: str) -> tuple[str, int]:

    if not target:
        raise ValueError("Строка для поиска не может быть пустой")

    count = text.count(target)
    updated_text = text.replace(target, replacement)
    return updated_text, count
