
import json
from typing import Any

from pipeline.db import get_connection
from rag.chunk_models import Chunk


class VectorStore:

    def __init__(self):
        pass

    def add_chunks(
        self,
        chunks: list[Chunk],
        embeddings: list[list[float]],
    ) -> int:

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Each chunk must have exactly one embedding."
            )

        if not chunks:
            return 0

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO rag_chunks (
                chunk_id,
                content,
                source,
                metadata,
                embedding
            )
            VALUES (
                %s, %s, %s, %s::jsonb, %s::vector
            )
            ON CONFLICT (chunk_id)
            DO UPDATE SET
                content = EXCLUDED.content,
                source = EXCLUDED.source,
                metadata = EXCLUDED.metadata,
                embedding = EXCLUDED.embedding
        """

        try:
            rows = []

            for chunk, embedding in zip(chunks, embeddings):

                if not embedding:
                    raise ValueError("Embedding cannot be empty.")

                metadata = json.dumps(chunk.metadata)

                vector = "[" + ",".join(
                    str(float(value)) for value in embedding
                ) + "]"

                rows.append((
                    chunk.chunk_id,
                    chunk.content,
                    chunk.metadata["source"],
                    metadata,
                    vector,
                ))

            cursor.executemany(query, rows)
            connection.commit()

            return len(rows)

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    def count_chunks(self) -> int:

        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                "SELECT COUNT(*) FROM rag_chunks"
            )

            result = cursor.fetchone()

            return result[0]

        finally:
            cursor.close()
            connection.close()
