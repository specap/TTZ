from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from file_processor import find_and_replace
from file_reader import read_text_file
from file_writer import write_text_file
from models import Base, Category, ProcessingLog, StoredFile

engine = create_engine("sqlite:///storage.db")
Session = sessionmaker(bind=engine)


def init_db():
    Base.metadata.create_all(engine)


def run_demo():
    init_db()

    input_dir = Path("storage/input")
    output_dir = Path("storage/output")
    input_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    src_path = input_dir / "sample.txt"
    src_path.write_text("Система работы с файлами. Система готова к работе.", encoding="utf-8")

    with Session() as session:
        if not session.query(Category).first():
            session.add_all([
                Category(code="TXT", name="Текстовые документы", description="Файлы UTF-8"),
                Category(code="LOG", name="Журналы событий", description="Системные логи"),
                Category(code="CFG", name="Конфигурации", description="Файлы настроек"),
            ])
            session.commit()

        category = session.query(Category).filter_by(code="TXT").first()
        file_record = session.query(StoredFile).filter_by(file_path=str(src_path)).first()

        if not file_record:
            file_record = StoredFile(
                category_id=category.id,
                file_name=src_path.name,
                file_path=str(src_path),
                size_bytes=src_path.stat().st_size,
            )
            session.add(file_record)
            session.commit()

        text = read_text_file(str(src_path))
        updated_text, count = find_and_replace(text, "Система", "Платформа")

        out_path = output_dir / "sample_out.txt"
        write_text_file(str(out_path), updated_text)

        log = ProcessingLog(
            source_file_id=file_record.id,
            output_path=str(out_path),
            search_query="Система",
            replace_with="Платформа",
            replacements_count=count,
        )
        session.add(log)
        session.commit()

        print("Категории:", session.query(Category).all())
        print("Файлы:", session.query(StoredFile).all())
        print("Журнал:", session.query(ProcessingLog).all())


if __name__ == "__main__":
    run_demo()