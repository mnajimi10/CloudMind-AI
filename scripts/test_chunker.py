
from pathlib import Path

from rag.document_loader import DocumentLoader
from rag.chunker import TextChunker


ROOT_DIR = Path(__file__).resolve().parents[1]

KNOWLEDGE_BASE_PATH = ROOT_DIR / "data" / "knowledge_base"


def main():

    loader = DocumentLoader(KNOWLEDGE_BASE_PATH)
    documents = loader.load_all()

    chunker = TextChunker(
        chunk_size=200,
        chunk_overlap=40,
    )

    chunks = chunker.split_documents(documents)

    print("Documents loaded:", len(documents))
    print("Chunks generated:", len(chunks))

    for chunk in chunks[:5]:
        print("\n" + "=" * 60)
        print("Chunk ID:", chunk.chunk_id)
        print("Metadata:", chunk.metadata)
        print("Content:")
        print(chunk.content[:300])


if __name__ == "__main__":
    main()
