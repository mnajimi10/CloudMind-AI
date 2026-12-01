import json
from pathlib import Path

from evaluation.generation_evaluator import evaluate_generation
from rag.pipeline import RAGPipeline


ROOT_DIR = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    ROOT_DIR / "evaluation" / "rag_eval_dataset.json"
)

REPORT_PATH = (
    ROOT_DIR / "reports" / "rag_generation_evaluation.json"
)


def main():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    rag_pipeline = RAGPipeline(
        knowledge_base_path=str(
            ROOT_DIR / "data" / "knowledge_base"
        )
    )

    report = evaluate_generation(
        dataset=dataset,
        rag_pipeline=rag_pipeline
    )

    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(REPORT_PATH, "w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(json.dumps(report, indent=4, ensure_ascii=False))

    print(f"\nReport saved to: {REPORT_PATH}")


if __name__ == "__main__":
    main()