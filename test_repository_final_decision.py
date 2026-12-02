from pathlib import Path

from slrresearch.repositories.human_review_repository import (
    HumanReviewRepository
)

test_file = Path("data/test_final_decision.json")

if test_file.exists():
    test_file.unlink()

repository = HumanReviewRepository(file_path=str(test_file))

review = {
    "article_title": "Agentic AI in Education",
    "ai_decision": "uncertain",
    "human_decision": "include",
    "review_id": "test-review-002",
    "human_comment": "The article meets the criteria.",
    "review_status": "reviewed"
}

repository.save(review)

print("Test 1 passed: reviewed article saved")

result = repository.update_final_decision(
    "test-review-002"
)

assert result is True

print("Test 2 passed: final decision calculated")

saved_review = repository.get_all()[0]

assert saved_review["ai_decision"] == "uncertain"
assert saved_review["human_decision"] == "include"
assert saved_review["final_decision"] == "include"
assert saved_review["final_status"] == "finalized"

print("Test 3 passed: final decision persisted")
print("Test 4 passed: AI and human decisions preserved")

test_file.unlink()

print("\nAll repository final decision tests passed!")