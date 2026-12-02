from slrresearch.services.search.human_review_service import (
    HumanReviewService
)

from slrresearch.schemas.full_text_screening_result import (
    FullTextScreeningResult
)


# Test 1: Create uncertain review item

screening_result = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="uncertain",
    justification=(
        "Agent autonomy is not sufficiently described."
    ),
    matched_criteria=[],
    exclusion_reasons=[],
    evidence=[],
    requires_human_validation=True
)

review_item = HumanReviewService.create_review_item(
    article_title="Agentic AI in Education",
    screening_result=screening_result
)

assert review_item["ai_decision"] == "uncertain"
print("Test 1 passed: uncertain decision preserved")


# Test 2: Review status is pending

assert review_item["review_status"] == "pending"
print("Test 2 passed: human review pending")


# Test 3: Human decision is empty

assert review_item["human_decision"] is None
print("Test 3 passed: human decision not assigned")


# Test 4: Human comment is empty

assert review_item["human_comment"] is None
print("Test 4 passed: human comment not assigned")


# Test 5: Article title preserved

assert review_item["article_title"] == "Agentic AI in Education"
print("Test 5 passed: article title preserved")


print("\nAll HumanReviewService tests passed!")