def build_response(query, results):
    """Build a structured answer with relevant source citations."""

    if not results or results[0]["score"] < 0.25:
        return {
            "question": query,
            "answer": "Not found in the provided documents.",
            "status": "not_found",
            "citations": []
        }

    best_result = results[0]

    citations = [
        {
            "chunk_id": best_result["id"],
            "source": best_result["source"],
            "excerpt": best_result["text"]
        }
    ]

    return {
        "question": query,
        "answer": best_result["text"],
        "status": "success",
        "citations": citations
    }
