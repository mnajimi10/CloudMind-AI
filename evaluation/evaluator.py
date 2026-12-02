
def evaluate_retrieval(
    dataset,
    retriever,
    top_k=5,
    min_similarity=0.30
):
    answerable_cases = [
        case for case in dataset if case["answerable"]
    ]

    unanswerable_cases = [
        case for case in dataset if not case["answerable"]
    ]

    hits = []
    reciprocal_ranks = []
    precision_scores = []
    recall_scores = []
    abstentions = []
    per_question = []

    for case in dataset:
        results = retriever.search(
            query=case["question"],
            top_k=top_k,
            min_similarity=min_similarity
        )

        # Preserve source order while removing duplicates.
        retrieved_sources = list(dict.fromkeys(
            result["source"] for result in results
        ))

        expected_sources = set(case["expected_sources"])

        hit = None
        reciprocal_rank = None
        precision_at_k = None
        recall_at_k = None
        abstained = None

        if case["answerable"]:
            relevant_sources = (
                expected_sources.intersection(retrieved_sources)
            )

            hit = bool(relevant_sources)
            hits.append(hit)

            precision_at_k = (
                len(relevant_sources) / len(retrieved_sources)
                if retrieved_sources else 0
            )

            recall_at_k = (
                len(relevant_sources) / len(expected_sources)
                if expected_sources else 0
            )

            first_rank = next(
                (
                    index + 1
                    for index, source in enumerate(retrieved_sources)
                    if source in expected_sources
                ),
                None
            )

            reciprocal_rank = (
                1 / first_rank if first_rank else 0
            )

            reciprocal_ranks.append(reciprocal_rank)
            precision_scores.append(precision_at_k)
            recall_scores.append(recall_at_k)

        else:
            abstained = len(results) == 0
            abstentions.append(abstained)

        per_question.append({
            "id": case["id"],
            "question": case["question"],
            "retrieved_sources": retrieved_sources,
            "hit": hit,
            "precision_at_k": precision_at_k,
            "recall_at_k": recall_at_k,
            "reciprocal_rank": reciprocal_rank,
            "abstained": abstained
        })

    return {
        "total_questions": len(dataset),
        "answerable_questions": len(answerable_cases),
        "unanswerable_questions": len(unanswerable_cases),

        "hit_rate_at_k": (
            sum(hits) / len(hits) if hits else 0
        ),

        "precision_at_k": (
            sum(precision_scores) / len(precision_scores)
            if precision_scores else 0
        ),

        "recall_at_k": (
            sum(recall_scores) / len(recall_scores)
            if recall_scores else 0
        ),

        "mrr": (
            sum(reciprocal_ranks) / len(reciprocal_ranks)
            if reciprocal_ranks else 0
        ),

        "abstention_rate": (
            sum(abstentions) / len(abstentions)
            if abstentions else 0
        ),

        "per_question": per_question
    }
