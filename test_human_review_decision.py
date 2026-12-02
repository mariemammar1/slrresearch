from slrresearch.services.search.human_review_service import (
    HumanReviewService
)

from slrresearch.schemas.full_text_screening_result import (
    FullTextScreeningResult
)


screening_result = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="uncertain",
    justification="Agent autonomy is unclear.",
    evidence=[]
)

review_item = HumanReviewService.create_review_item(
    article_title="Agentic AI in Education",
    screening_result=screening_result
)


# Test 1: Researcher submits include
reviewed_item = HumanReviewService.submit_decision(
    review_item=review_item,
    human_decision="include",
    human_comment="The article confirms agent autonomy."
)

assert reviewed_item["human_decision"] == "include"
print("Test 1 passed: researcher decision recorded")


# Test 2: Comment recorded
assert reviewed_item["human_comment"] == (
    "The article confirms agent autonomy."
)
print("Test 2 passed: researcher comment recorded")


# Test 3: Review status updated
assert reviewed_item["review_status"] == "reviewed"
print("Test 3 passed: review status updated")


# Test 4: AI decision preserved
assert reviewed_item["ai_decision"] == "uncertain"
print("Test 4 passed: original AI decision preserved")


# Test 5: Duplicate review rejected
try:
    HumanReviewService.submit_decision(
        review_item=review_item,
        human_decision="exclude",
        human_comment="Second decision"
    )
    assert False, "A second review should not be accepted."

except ValueError:
    print("Test 5 passed: duplicate review rejected")


print("\nAll human review decision tests passed!")