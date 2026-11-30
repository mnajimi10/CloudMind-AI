
from pathlib import Path

from rag.document_loader import DocumentLoader
from rag.chunker import TextChunker
from rag.embeddings import TextEmbedder


ROOT_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_PATH = ROOT_DIR / "data" / "knowledge_base"


def main():
    # 1. Load documents
    loader = DocumentLoader(KNOWLEDGE_BASE_PATH)
    documents = loader.load_all()

    # 2. Split documents into chunks
    chunker = TextChunker(
        chunk_size=200,
        chunk_overlap=40,
    )
    chunks = chunker.split_documents(documents)

    # 3. Generate embeddings
    embedder = TextEmbedder()

    texts = [chunk.content for chunk in chunks]
    vectors = embedder.embed_documents(texts)

    # 4. Generate a query embedding
    query = "How can I reduce Azure virtual machine costs?"
    query_vector = embedder.embed_query(query)

    # 5. Display results
    print("Documents:", len(documents))
    print("Chunks:", len(chunks))
    print("Embeddings:", len(vectors))
    print("Embedding dimension:", embedder.dimension)

    if vectors:
        print("First vector length:", len(vectors[0]))
        print("Query vector length:", len(query_vector))
        print("First vector preview:", vectors[0][:5])


if __name__ == "__main__":
    main()
