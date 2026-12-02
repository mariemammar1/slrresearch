
from pathlib import Path

from slrresearch.services.search.human_review_service import HumanReviewService
from slrresearch.repositories.human_review_repository import HumanReviewRepository

test_file = Path("data/test_same_title.json")

if test_file.exists():
    test_file.unlink()

repository = HumanReviewRepository(file_path=str(test_file))

# Two reviews with the same article title but different IDs
review_1 = {
    "review_id": "review-001",
    "article_title": "Agentic AI in Education",
    "ai_decision": "uncertain",
    "review_status": "pending",
    "human_decision": None,
    "human_comment": None
}

review_2 = {
    "review_id": "review-002",
    "article_title": "Agentic AI in Education",
    "ai_decision": "include",
    "review_status": "pending",
    "human_decision": None,
    "human_comment": None
}

repository.save(review_1)
repository.save(review_2)

# Submit a decision for the first review only
HumanReviewService.submit_and_save_decision(
    review_1,
    "exclude",
    "Does not meet the criteria.",
    repository
)

saved_reviews = repository.get_all()

# Verify that only the first review was updated
assert saved_reviews[0]["human_decision"] == "exclude"
assert saved_reviews[0]["review_status"] == "reviewed"

assert saved_reviews[1]["human_decision"] is None
assert saved_reviews[1]["review_status"] == "pending"

assert saved_reviews[0]["review_id"] != saved_reviews[1]["review_id"]
assert saved_reviews[0]["article_title"] == saved_reviews[1]["article_title"]

print("Test 1 passed: two reviews with the same title saved")
print("Test 2 passed: different review IDs")
print("Test 3 passed: only the selected review was updated")

test_file.unlink()

print("\nAll same-title review tests passed!")
