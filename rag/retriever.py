
from pipeline.db import get_connection
from rag.embeddings import TextEmbedder


class Retriever:

    def __init__(self, embedder: TextEmbedder):
        self.embedder = embedder

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[dict]:

        if not query.strip():
            raise ValueError("Query cannot be empty.")

        if not 1 <= top_k <= 50:
            raise ValueError("top_k must be between 1 and 50.")

        query_embedding = self.embedder.embed_query(query)

        vector = "[" + ",".join(
            str(float(value))
            for value in query_embedding
        ) + "]"

        sql_query = """
            SELECT
                chunk_id,
                content,
                source,
                metadata,
                1 - (embedding <=> %s::vector) AS similarity
            FROM rag_chunks
            ORDER BY embedding <=> %s::vector
            LIMIT %s
        """

        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                sql_query,
                (vector, vector, top_k),
            )

            rows = cursor.fetchall()

            results = []

            for row in rows:
                results.append({
                    "chunk_id": row[0],
                    "content": row[1],
                    "source": row[2],
                    "metadata": row[3],
                    "similarity": float(row[4]),
                })

            return results

        finally:
            cursor.close()
            connection.close()
