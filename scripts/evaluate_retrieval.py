import json
from pathlib import Path

from evaluation.evaluator import evaluate_retrieval
from rag.embeddings import TextEmbedder
from rag.retriever import Retriever


ROOT_DIR = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    ROOT_DIR / "evaluation" / "rag_eval_dataset.json"
)

REPORT_PATH = (
    ROOT_DIR / "reports" / "rag_retrieval_evaluation.json"
)


def main():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    embedder = TextEmbedder()
    retriever = Retriever(embedder)

    report = evaluate_retrieval(
        dataset=dataset,
        retriever=retriever,
        top_k=5,
        min_similarity=0.30
    )

    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(REPORT_PATH, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print(json.dumps(report, indent=4, ensure_ascii=False))

    print(f"\nEvaluation report saved to: {REPORT_PATH}")


if __name__ == "__main__":
    main()