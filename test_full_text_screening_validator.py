from slrresearch.schemas.full_text_screening_result import (
    FullTextScreeningResult
)
from slrresearch.validators.full_text_screening_validator import (
    FullTextScreeningValidator
)


chunks = [
    {
        "chunk_id": 1,
        "page_number": 4,
        "text": (
            "Agentic AI systems support students "
            "in educational environments."
        )
    },
    {
        "chunk_id": 2,
        "page_number": 7,
        "text": (
            "Autonomous agents help learners "
            "complete educational tasks."
        )
    }
]


# Test 1: Valid evidence
valid_result = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="include",
    justification="The article discusses agentic AI in education.",
    matched_criteria=["Agentic AI education students"],
    evidence=[
        {
            "criterion": "Agentic AI education students",
            "page_number": 4,
            "excerpt": (
                "Agentic AI systems support students "
                "in educational environments."
            )
            }
        
    ]
)

errors = FullTextScreeningValidator.validate(
    valid_result, chunks
)

assert errors == []
print("Test 1 passed: valid evidence accepted")


# Test 2: Fake excerpt
fake_result = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="include",
    justification="Fake evidence test.",
    evidence=[
        {
            "criterion": "Agentic AI education students",
            "page_number": 4,
            "excerpt": "Agentic AI improves student grades by 90%."
        }
    ]
)

errors = FullTextScreeningValidator.validate(
    fake_result, chunks
)

assert len(errors) == 1
assert "Evidence excerpt not found" in errors[0]
print("Test 2 passed: fake evidence rejected")


# Test 3: Nonexistent page
invalid_page_result = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="include",
    justification="Invalid page test.",
    evidence=[
        {
            "criterion": "Agentic AI education students",
            "page_number": 99,
            "excerpt": "Some evidence."
        }
    ]
)

errors = FullTextScreeningValidator.validate(
    invalid_page_result, chunks
)

assert len(errors) == 1
assert "Page 99 does not exist" in errors[0]
print("Test 3 passed: nonexistent page rejected")


# Test 4: No evidence
empty_evidence_result = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="uncertain",
    justification="Insufficient evidence.",
    evidence=[]
)

errors = FullTextScreeningValidator.validate(
    empty_evidence_result, chunks
)

assert errors == []
print("Test 4 passed: empty evidence handled")


print("\nAll FullTextScreeningValidator tests passed!")