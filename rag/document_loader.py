
from pathlib import Path

from rag.models import Document


SUPPORTED_EXTENSIONS = {".md", ".txt"}


class DocumentLoader:

    def __init__(self, knowledge_base_path: str | Path):
        self.knowledge_base_path = Path(
            knowledge_base_path
        ).resolve()

        if not self.knowledge_base_path.exists():
            raise FileNotFoundError(
                f"Knowledge base not found: {self.knowledge_base_path}"
            )

        if not self.knowledge_base_path.is_dir():
            raise NotADirectoryError(
                f"Expected a directory: {self.knowledge_base_path}"
            )

    def load_file(self, file_path: str | Path) -> Document:
        path = Path(file_path).resolve()

        # Prevent reading files outside the knowledge base.
        if not path.is_relative_to(self.knowledge_base_path):
            raise ValueError(
                "File is outside the knowledge base directory."
            )

        if not path.is_file():
            raise FileNotFoundError(
                f"Document not found: {path}"
            )

        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file format: {path.suffix}"
            )

        content = path.read_text(
            encoding="utf-8"
        ).strip()

        if not content:
            raise ValueError(
                f"Document is empty: {path.name}"
            )

        return Document(
            content=content,
            source=path.name,
            file_type=path.suffix.lower().lstrip("."),
            file_path=str(path),
        )

    def load_all(self) -> list[Document]:
        documents = []

        for path in sorted(
            self.knowledge_base_path.rglob("*")
        ):
            if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
                documents.append(self.load_file(path))

        return documents
