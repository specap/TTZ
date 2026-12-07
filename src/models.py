from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    code = Column(String(20), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)

    files = relationship("StoredFile", back_populates="category")

    def __repr__(self):
        return f"Category(id={self.id}, code={self.code!r}, name={self.name!r})"


class StoredFile(Base):
    __tablename__ = "files"

    id = Column(Integer, primary_key=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    file_name = Column(String(255), nullable=False)
    file_path = Column(String(500), unique=True, nullable=False)
    encoding = Column(String(20), nullable=False, default="utf-8")
    size_bytes = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now)

    category = relationship("Category", back_populates="files")
    logs = relationship("ProcessingLog", back_populates="source_file")

    def __repr__(self):
        return f"StoredFile(id={self.id}, name={self.file_name!r}, size={self.size_bytes})"


class ProcessingLog(Base):
    __tablename__ = "processing_logs"

    id = Column(Integer, primary_key=True)
    source_file_id = Column(Integer, ForeignKey("files.id"), nullable=False)
    output_path = Column(String(500), nullable=False)
    search_query = Column(String(255), nullable=False)
    replace_with = Column(String(255), nullable=False)
    replacements_count = Column(Integer, nullable=False, default=0)
    status = Column(String(30), nullable=False, default="PROCESSED")
    processed_at = Column(DateTime, default=datetime.now)

    source_file = relationship("StoredFile", back_populates="logs")

    def __repr__(self):
        return (
            f"ProcessingLog(id={self.id}, file_id={self.source_file_id}, "
            f"replacements={self.replacements_count}, status={self.status!r})"
        )