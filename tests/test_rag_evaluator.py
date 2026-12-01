from evaluation.evaluator import evaluate_retrieval


class FakeRetriever:

    def search(self, query, top_k, min_similarity):
        results = {
            "Question A": [
                {"source": "irrelevant.md"},
                {"source": "expected.md"}
            ],
            "Question B": [
                {"source": "other.md"}
            ],
            "Question C": []
        }

        return results[query]


def test_evaluate_retrieval_metrics():

    dataset = [
        {
            "id": "RAG-001",
            "question": "Question A",
            "expected_sources": ["expected.md"],
            "answerable": True
        },
        {
            "id": "RAG-002",
            "question": "Question B",
            "expected_sources": ["expected.md"],
            "answerable": True
        },
        {
            "id": "RAG-003",
            "question": "Question C",
            "expected_sources": [],
            "answerable": False
        }
    ]

    retriever = FakeRetriever()

    report = evaluate_retrieval(
        dataset=dataset,
        retriever=retriever,
        top_k=5,
        min_similarity=0.30
    )

    assert report["total_questions"] == 3
    assert report["hit_rate_at_k"] == 0.5
    assert report["mrr"] == 0.25
    assert report["abstention_rate"] == 1.0