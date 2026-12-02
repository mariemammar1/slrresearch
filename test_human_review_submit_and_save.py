from pathlib import Path
from slrresearch.services.search.human_review_service import HumanReviewService
from slrresearch.repositories.human_review_repository import HumanReviewRepository

test_file = Path("data/test_submit_and_save.json")

if test_file.exists():
    test_file.unlink()

repository = HumanReviewRepository(file_path=str(test_file))

review_item = {
    "article_title": "Agentic AI in Education",
    "ai_decision": "uncertain",
    "review_id": "test-review-003",
    "ai_justification": "Evidence needs human verification.",
    "matched_criteria": [],
    "exclusion_reasons": [],
    "evidence": [],
    "review_status": "pending",
    "human_decision": None,
    "human_comment": None
}

repository.save(review_item)
print("Test 1 passed: pending review saved")

updated_review = HumanReviewService.submit_and_save_decision(
    review_item=review_item,
    human_decision="include",
    human_comment="The article meets the inclusion criteria.",
    repository=repository
)

print("Test 2 passed: human decision submitted")

saved_reviews = repository.get_all()

assert saved_reviews[0]["human_decision"] == "include"
assert saved_reviews[0]["human_comment"] == "The article meets the inclusion criteria."
assert saved_reviews[0]["review_status"] == "reviewed"

print("Test 3 passed: decision persisted")

assert updated_review["ai_decision"] == "uncertain"

print("Test 4 passed: original AI decision preserved")

test_file.unlink()

print("\nAll submit and save tests passed!")