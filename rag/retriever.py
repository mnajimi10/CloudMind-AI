
from pipeline.db import get_connection
from rag.embeddings import TextEmbedder


class Retriever:

    def __init__(self, embedder: TextEmbedder):
        self.embedder = embedder

    def search(
        self,
        query: str,
        top_k: int = 5,
        min_similarity: float = 0.30,
    ) -> list[dict]:

        if not query.strip():
            raise ValueError("Query cannot be empty.")

        if not 1 <= top_k <= 50:
            raise ValueError("top_k must be between 1 and 50.")

        if not 0 <= min_similarity <= 1:
            raise ValueError(
                "min_similarity must be between 0 and 1."
            )

        # 1. Generate query embedding
        query_embedding = self.embedder.embed_query(query)

        vector = "[" + ",".join(
            str(float(value))
            for value in query_embedding
        ) + "]"

        # 2. SQL query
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
            # 3. Execute query
            cursor.execute(
                sql_query,
                (vector, vector, top_k),
            )

            rows = cursor.fetchall()

            # 4. Convert database rows into dictionaries
            results = [
                {
                    "chunk_id": row[0],
                    "content": row[1],
                    "source": row[2],
                    "metadata": row[3],
                    "similarity": float(row[4]),
                }
                for row in rows
            ]

            # 5. Filter by minimum similarity
            filtered_results = [
                result
                for result in results
                if result["similarity"] >= min_similarity
            ]

            return filtered_results

        finally:
            cursor.close()
            connection.close()
