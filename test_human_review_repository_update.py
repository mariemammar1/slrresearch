from pathlib import Path

from slrresearch.repositories.human_review_repository import (
    HumanReviewRepository
)

test_file = Path("data/test_review_update.json")

if test_file.exists():
    test_file.unlink()

repository = HumanReviewRepository(file_path=str(test_file))

review = {
    "article_title": "Agentic AI in Education",
    "ai_decision": "uncertain",
    "review_id": "test-review-001",
    "human_decision": None,
    "human_comment": None,
    "review_status": "pending"
}

repository.save(review)
print("Test 1 passed: initial review saved")

updated_review = {
    **review,
    "human_decision": "include",
    "human_comment": "The article satisfies the criteria.",
    "review_status": "reviewed"
}

result = repository.update(updated_review)

assert result is True
print("Test 2 passed: review updated")

saved_reviews = repository.get_all()

assert len(saved_reviews) == 1
assert saved_reviews[0]["human_decision"] == "include"
assert saved_reviews[0]["review_status"] == "reviewed"

print("Test 3 passed: human decision persisted")

test_file.unlink()

print("\nAll repository update tests passed!")