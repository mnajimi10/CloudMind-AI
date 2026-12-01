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
    abstentions = []
    per_question = []

    for case in dataset:
        results = retriever.search(
            query=case["question"],
            top_k=top_k,
            min_similarity=min_similarity
        )

        retrieved_sources = [
            result["source"] for result in results
        ]

        expected_sources = set(case["expected_sources"])

        hit = None
        reciprocal_rank = None
        abstained = None

        if case["answerable"]:
            hit = bool(
                expected_sources.intersection(retrieved_sources)
            )

            hits.append(hit)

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

        else:
            abstained = len(results) == 0
            abstentions.append(abstained)

        per_question.append({
            "id": case["id"],
            "question": case["question"],
            "retrieved_sources": retrieved_sources,
            "hit": hit,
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