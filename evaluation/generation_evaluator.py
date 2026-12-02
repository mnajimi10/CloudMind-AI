def evaluate_generation(dataset, rag_pipeline):
    results = []

    keyword_scores = []
    abstention_results = []
    source_results = []

    for case in dataset:
        response = rag_pipeline.answer(
            query=case["question"],
            top_k=5,
            min_similarity=0.30
        )

        answer = response["answer"]
        sources = response["sources"]

        answer_lower = answer.lower()

        expected_keywords = case.get(
            "expected_keywords", []
        )

        matched_keywords = [
            keyword
            for keyword in expected_keywords
            if keyword.lower() in answer_lower
        ]

        if case["answerable"]:
            keyword_recall = (
                len(matched_keywords) / len(expected_keywords)
                if expected_keywords else 0
            )

            keyword_scores.append(keyword_recall)

            expected_sources = set(
                case.get("expected_sources", [])
            )

            returned_sources = {
                source["source"]
                for source in sources
            }

            source_hit = bool(
                expected_sources.intersection(returned_sources)
            )

            source_results.append(source_hit)

            abstained = False

        else:
            keyword_recall = None
            source_hit = None

            # Le RAG doit signaler qu'il ne dispose pas
            # des informations nécessaires.
            abstention_phrases = [
                "don't have enough information",
                "do not have enough information",
                "cannot answer",
                "couldn't find sufficient relevant information",
                "could not find sufficient relevant information",
                "not enough information",
                "cannot answer reliably",
            ]

            abstained = (
                len(sources) == 0
                and any(
                    phrase in answer_lower
                    for phrase in abstention_phrases
                )
            )

            abstention_results.append(abstained)

        results.append({
            "id": case["id"],
            "question": case["question"],
            "answer": answer,
            "sources": sources,
            "matched_keywords": matched_keywords,
            "keyword_recall": keyword_recall,
            "source_hit": source_hit,
            "correct_abstention": abstained
        })

    return {
        "total_questions": len(dataset),

        "average_keyword_recall": (
            sum(keyword_scores) / len(keyword_scores)
            if keyword_scores else 0
        ),

        "source_hit_rate": (
            sum(source_results) / len(source_results)
            if source_results else 0
        ),

        "correct_abstention_rate": (
            sum(abstention_results) / len(abstention_results)
            if abstention_results else 0
        ),

        "results": results
    }