
from rag.embeddings import TextEmbedder
from rag.retriever import Retriever


def main():

    embedder = TextEmbedder()

    retriever = Retriever(embedder)

    questions = [
        "How can I reduce Azure virtual machine costs?",
        "What are the best practices for Azure resource tagging?",
        "How can I optimize cloud spending?",
    ]

    for question in questions:

        print("\n" + "=" * 70)
        print("QUESTION:", question)
        print("=" * 70)

        results = retriever.search(
            query=question,
            top_k=5,
        )

        if not results:
            print("No relevant documents found.")
            continue

        for index, result in enumerate(results, start=1):

            print(f"\nResult {index}")
            print("Source:", result["source"])
            print(
                "Similarity:",
                round(result["similarity"], 4),
            )
            print("Content:")
            print(result["content"])


if __name__ == "__main__":
    main()
