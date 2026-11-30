
from pathlib import Path

from rag.document_loader import DocumentLoader
from rag.chunker import TextChunker
from rag.embeddings import TextEmbedder
from rag.vector_store import VectorStore


ROOT_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_PATH = ROOT_DIR / "data" / "knowledge_base"


def main():

    print("Loading documents...")

    loader = DocumentLoader(KNOWLEDGE_BASE_PATH)
    documents = loader.load_all()

    print(f"Loaded documents: {len(documents)}")

    print("Splitting documents...")

    chunker = TextChunker(
        chunk_size=200,
        chunk_overlap=40,
    )

    chunks = chunker.split_documents(documents)

    print(f"Generated chunks: {len(chunks)}")

    if not chunks:
        print("No chunks to index.")
        return

    print("Generating embeddings...")

    embedder = TextEmbedder()

    texts = [chunk.content for chunk in chunks]

    embeddings = embedder.embed_documents(texts)

    print("Saving chunks to PostgreSQL...")

    vector_store = VectorStore()

    inserted = vector_store.add_chunks(
        chunks,
        embeddings,
    )

    print(f"Chunks indexed: {inserted}")
    print(f"Total chunks in database: {vector_store.count_chunks()}")


if __name__ == "__main__":
    main()
