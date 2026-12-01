
from pathlib import Path

from rag.pipeline import RAGPipeline


ROOT_DIR = Path(__file__).resolve().parents[1]

KNOWLEDGE_BASE_PATH = ROOT_DIR / "data" / "knowledge_base"


def main():

    pipeline = RAGPipeline(
        knowledge_base_path=KNOWLEDGE_BASE_PATH,
    )

    question = (
        "How can I reduce my Azure virtual machine costs?"
    )

    print("Question:", question)

    print("\nGenerating answer...\n")

    result = pipeline.answer(
        query=question,
        top_k=5,
    )

    print("ANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print("-", source)


if __name__ == "__main__":
    main()
