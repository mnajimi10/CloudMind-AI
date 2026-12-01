from evaluation.generation_evaluator import evaluate_generation


class FakeRAGPipeline:

    def answer(self, question, top_k, min_similarity):
        if question == "Question answerable":
            return {
                "answer": "Azure resource tags help organize costs.",
                "sources": [
                    {
                        "source": "azure_resource_tagging.md",
                        "chunk_id": "chunk-001",
                        "similarity": 0.85
                    }
                ]
            }

        return {
            "answer": "I don't have enough information to answer.",
            "sources": []
        }


def test_generation_evaluation():

    dataset = [
        {
            "id": "RAG-001",
            "question": "Question answerable",
            "expected_sources": [
                "azure_resource_tagging.md"
            ],
            "expected_keywords": [
                "resource",
                "tags",
                "cost"
            ],
            "answerable": True
        },
        {
            "id": "RAG-002",
            "question": "Question unanswerable",
            "expected_sources": [],
            "expected_keywords": [],
            "answerable": False
        }
    ]

    report = evaluate_generation(
        dataset,
        FakeRAGPipeline()
    )

    assert report["total_questions"] == 2
    assert report["average_keyword_recall"] == 1.0
    assert report["source_hit_rate"] == 1.0
    assert report["correct_abstention_rate"] == 1.0