from slrresearch.services.search.full_text_evidence_retriever import (
    FullTextEvidenceRetriever
)


retriever = FullTextEvidenceRetriever(top_k=2)


chunks = [
    {
        "chunk_id": 1,
        "page_number": 1,
        "text": (
            "This article discusses traditional teaching "
            "methods and classroom activities."
        )
    },
    {
        "chunk_id": 2,
        "page_number": 4,
        "text": (
            "Agentic AI systems use autonomous agents "
            "to support students in educational environments."
        )
    },
    {
        "chunk_id": 3,
        "page_number": 8,
        "text": (
            "The proposed autonomous agent interacts "
            "with students and performs educational tasks."
        )
    },
    {
        "chunk_id": 4,
        "page_number": 10,
        "text": (
            "This paper discusses computer vision "
            "and image classification."
        )
    }
]


criterion = (
    "Agentic AI autonomous agents education students"
)


# Test 1: Tokenization
tokens = retriever.tokenize(
    "Agentic AI systems in Education!"
)

assert "agentic" in tokens
assert "education" in tokens
assert "systems" in tokens

print("Test 1 passed: tokenization")


# Test 2: Retrieval and ranking
results = retriever.retrieve(
    chunks,
    criterion
)

print("\nRetrieved results:")

for result in results:

    print({
        "chunk_id": result["chunk_id"],
        "page_number": result["page_number"],
        "score": result["score"],
        "matched_keywords": result["matched_keywords"]
    })


assert len(results) == 2

assert results[0]["chunk_id"] == 2
assert results[1]["chunk_id"] == 3

assert results[0]["score"] >= results[1]["score"]

print("\nTest 2 passed: Top-K ranking")


# Test 3: Page traceability
assert results[0]["page_number"] == 4
assert results[1]["page_number"] == 8

print("Test 3 passed: page traceability")


# Test 4: No relevant chunks
irrelevant_results = retriever.retrieve(
    chunks,
    "quantum physics particle collision"
)

assert irrelevant_results == []

print("Test 4 passed: irrelevant chunks ignored")


# Test 5: Empty criterion
empty_results = retriever.retrieve(
    chunks,
    ""
)

assert empty_results == []

print("Test 5 passed: empty criterion handled")


print("\nAll FullTextEvidenceRetriever tests passed!")