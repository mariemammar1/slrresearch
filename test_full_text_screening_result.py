from pydantic import ValidationError

from slrresearch.schemas.full_text_screening_result import (
    FullTextScreeningResult,
    Evidence
)


# Test 1: Valid include result

result = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="include",
    justification="The study demonstrates autonomous agents in education.",
    matched_criteria=[
        "Agentic AI technology is used",
        "Educational context is present"
    ],
    evidence=[
        Evidence(
            criterion="Agentic AI technology is used",
            page_number=4,
            excerpt="The autonomous agent interacts with learners."
        )
    ]
)

assert result.decision == "include"
assert len(result.evidence) == 1
assert result.evidence[0].page_number == 4
assert result.requires_human_validation is True

print("Test 1 passed: valid include result")


# Test 2: Valid exclude result

exclude_result = FullTextScreeningResult(
    article_title="Traditional chatbot in education",
    decision="exclude",
    justification="The system does not demonstrate agentic behavior.",
    exclusion_reasons=[
        "No autonomous agent behavior identified"
    ]
)

assert exclude_result.decision == "exclude"
assert len(exclude_result.exclusion_reasons) == 1

print("Test 2 passed: valid exclude result")


# Test 3: Valid uncertain result

uncertain_result = FullTextScreeningResult(
    article_title="AI-supported learning",
    decision="uncertain",
    justification="Insufficient evidence about agent autonomy."
)

assert uncertain_result.decision == "uncertain"

print("Test 3 passed: valid uncertain result")


# Test 4: Invalid decision

try:

    FullTextScreeningResult(
        article_title="Invalid article",
        decision="maybe",
        justification="Invalid decision"
    )

    raise AssertionError("Invalid decision should be rejected")

except ValidationError:

    print("Test 4 passed: invalid decision rejected")


# Test 5: Invalid page number

try:

    Evidence(
        criterion="Agentic AI",
        page_number=0,
        excerpt="Some evidence"
    )

    raise AssertionError("Invalid page number should be rejected")

except ValidationError:

    print("Test 5 passed: invalid page number rejected")


print("\nAll FullTextScreeningResult tests passed!")