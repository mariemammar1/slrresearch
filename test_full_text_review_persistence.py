import json
from pathlib import Path

from slrresearch.repositories.human_review_repository import (
    HumanReviewRepository
)

test_file = Path("data/test_agent_reviews.json")

if test_file.exists():
    test_file.unlink()

repository = HumanReviewRepository(file_path=str(test_file))

review = {
    "article_title": "Agentic AI in Education",
    "ai_decision": "include",
    "ai_justification": "The article satisfies the criteria.",
    "matched_criteria": ["Agentic AI", "Education"],
    "exclusion_reasons": [],
    "evidence": [],
    "review_status": "pending",
    "human_decision": None,
    "human_comment": None
}

repository.save(review)

print("Test 1 passed: review saved")

saved_reviews = repository.get_all()

assert len(saved_reviews) == 1
assert saved_reviews[0]["article_title"] == "Agentic AI in Education"

print("Test 2 passed: review retrieved")

assert saved_reviews[0]["review_status"] == "pending"
assert saved_reviews[0]["human_decision"] is None

print("Test 3 passed: pending status preserved")

with test_file.open("r", encoding="utf-8") as file:
    data = json.load(file)

assert data[0]["ai_decision"] == "include"

print("Test 4 passed: JSON content verified")

test_file.unlink()

print("\nAll persistence tests passed!")