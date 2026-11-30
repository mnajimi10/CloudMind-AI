
from pathlib import Path

from rag.pipeline import RAGPipeline


ROOT_DIR = Path(__file__).resolve().parents[1]

KNOWLEDGE_BASE_PATH = ROOT_DIR / "data" / "knowledge_base"


def main():

    pipeline = RAGPipeline(
        knowledge_base_path=KNOWLEDGE_BASE_PATH,
        chunk_size=200,
        chunk_overlap=40,
    )

    print("\n--- DOCUMENT INDEXING ---")

    indexing_result = pipeline.index_documents()

    print(indexing_result)

    print("\n--- SEMANTIC RETRIEVAL ---")

    question = (
        "How can I reduce my Azure cloud infrastructure costs?"
    )

    results = pipeline.retrieve(
        query=question,
        top_k=5,
    )

    print("Question:", question)

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("Source:", result["source"])
        print("Similarity:", round(result["similarity"], 4))
        print("Content:", result["content"])


if __name__ == "__main__":
    main()
