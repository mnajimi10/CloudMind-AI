
import hashlib
import re

from rag.models import Document
from rag.chunk_models import Chunk


class TextChunker:

    def __init__(
        self,
        chunk_size: int = 200,
        chunk_overlap: int = 40,
    ):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive.")

        if chunk_overlap < 0:
            raise ValueError("chunk_overlap cannot be negative.")

        if chunk_overlap >= chunk_size:
            raise ValueError(
                "chunk_overlap must be smaller than chunk_size."
            )

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split_document(self, document: Document) -> list[Chunk]:

        words = re.findall(r"\S+", document.content)

        if not words:
            return []

        chunks = []
        step = self.chunk_size - self.chunk_overlap

        for start in range(0, len(words), step):

            end = min(start + self.chunk_size, len(words))

            chunk_content = " ".join(words[start:end])

            if not chunk_content:
                continue

            chunk_hash = hashlib.sha256(
                (
                    document.source
                    + str(start)
                    + chunk_content
                ).encode("utf-8")
            ).hexdigest()[:16]

            chunk_id = f"{document.source}:{chunk_hash}"

            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    content=chunk_content,
                    metadata={
                        "source": document.source,
                        "file_type": document.file_type,
                        "file_path": document.file_path,
                        "chunk_index": len(chunks),
                        "start_word": start,
                        "end_word": end,
                    },
                )
            )

            if end == len(words):
                break

        return chunks

    def split_documents(
        self,
        documents: list[Document],
    ) -> list[Chunk]:

        all_chunks = []

        for document in documents:
            all_chunks.extend(
                self.split_document(document)
            )

        return all_chunks
