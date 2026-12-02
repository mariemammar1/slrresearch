import json
from pathlib import Path

from slrresearch.repositories.human_review_repository import (
    HumanReviewRepository
)


test_file = Path("data/test_human_reviews.json")

# Clean previous test file
if test_file.exists():
    test_file.unlink()


repository = HumanReviewRepository(
    file_path=str(test_file)
)


# Test 1: JSON file created
assert test_file.exists()
print("Test 1 passed: JSON file created")


# Test 2: Empty repository
reviews = repository.get_all()

assert reviews == []
print("Test 2 passed: empty repository initialized")


# Test 3: Save a human review
review = {
    "article_title": "Agentic AI in Education",
    "ai_decision": "uncertain",
    "human_decision": "include",
    "human_comment": "Agent autonomy confirmed.",
    "review_status": "reviewed"
}

repository.save(review)

print("Test 3 passed: human review saved")


# Test 4: Retrieve saved review
reviews = repository.get_all()

assert len(reviews) == 1
assert reviews[0]["human_decision"] == "include"

print("Test 4 passed: saved review retrieved")


# Test 5: Data preserved in JSON
with test_file.open("r", encoding="utf-8") as file:
    saved_data = json.load(file)

assert saved_data[0]["article_title"] == (
    "Agentic AI in Education"
)

print("Test 5 passed: JSON data verified")


# Cleanup
test_file.unlink()

print("\nAll HumanReviewRepository tests passed!")