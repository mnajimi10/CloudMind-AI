
from pathlib import Path
from rag.generator import RAGGenerator
from rag.document_loader import DocumentLoader
from rag.chunker import TextChunker
from rag.embeddings import TextEmbedder
from rag.vector_store import VectorStore
from rag.retriever import Retriever


class RAGPipeline:

    def __init__(
        self,
        knowledge_base_path: str | Path,
        chunk_size: int = 200,
        chunk_overlap: int = 40,
    ):

        self.loader = DocumentLoader(knowledge_base_path)

        self.chunker = TextChunker(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

        self.embedder = TextEmbedder()

        self.vector_store = VectorStore()

        self.retriever = Retriever(self.embedder)

        self.generator = RAGGenerator()

    def index_documents(self) -> dict:

        documents = self.loader.load_all()

        chunks = self.chunker.split_documents(documents)

        if not chunks:
            return {
                "documents_loaded": len(documents),
                "chunks_generated": 0,
                "chunks_indexed": 0,
            }

        texts = [chunk.content for chunk in chunks]

        embeddings = self.embedder.embed_documents(texts)

        indexed_count = self.vector_store.add_chunks(
            chunks,
            embeddings,
        )

        return {
            "documents_loaded": len(documents),
            "chunks_generated": len(chunks),
            "chunks_indexed": indexed_count,
        }

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        min_similarity: float = 0.30,
    ) -> list[dict]:

        return self.retriever.search(
            query=query,
            top_k=top_k,
            min_similarity=min_similarity,
        )


    def answer(
        self,
        query: str,
        top_k: int = 5,
        min_similarity: float = 0.30,
    ) -> dict:

        retrieved_chunks = self.retrieve(
            query=query,
            top_k=top_k,
            min_similarity=min_similarity,
        )

        result = self.generator.generate(
            question=query,
            retrieved_chunks=retrieved_chunks,
        )

        return result
