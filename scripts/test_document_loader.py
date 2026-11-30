
from pathlib import Path

from rag.document_loader import DocumentLoader


ROOT_DIR = Path(__file__).resolve().parents[1]

KNOWLEDGE_BASE_PATH = ROOT_DIR / "data" / "knowledge_base"


def main():
    loader = DocumentLoader(KNOWLEDGE_BASE_PATH)

    documents = loader.load_all()

    print(f"\nDocuments loaded: {len(documents)}")

    for document in documents:
        print("\n" + "=" * 60)
        print("Source:", document.source)
        print("Type:", document.file_type)
        print("Path:", document.file_path)
        print("Content length:", len(document.content))
        print("Preview:")
        print(document.content[:300])


if __name__ == "__main__":
    main()
