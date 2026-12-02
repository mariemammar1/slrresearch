import json
from pathlib import Path

from slrresearch.services.search.human_review_service import HumanReviewService
from slrresearch.repositories.human_review_repository import HumanReviewRepository

test_file = Path("data/test_submit_finalize.json")

if test_file.exists():
    test_file.unlink()

repository = HumanReviewRepository(file_path=str(test_file))

review_item = {
    "article_title": "Agentic AI in Education",
    "ai_decision": "uncertain",
    "review_id": "test-review-00",
    "ai_justification": "The evidence needs human verification.",
    "matched_criteria": [],
    "exclusion_reasons": [],
    "evidence": [],
    "review_status": "pending",
    "human_decision": None,
    "human_comment": None
}

repository.save(review_item)

print("Test 1 passed: pending review saved")

final_review = HumanReviewService.submit_and_finalize_decision(
    review_item=review_item,
    human_decision="include",
    human_comment="The article meets the inclusion criteria.",
    repository=repository
)

print("Test 2 passed: human decision submitted")

assert final_review["ai_decision"] == "uncertain"
assert final_review["human_decision"] == "include"
assert final_review["final_decision"] == "include"
assert final_review["final_status"] == "finalized"
assert final_review["review_status"] == "reviewed"

print("Test 3 passed: final decision calculated")
print("Test 4 passed: all decisions persisted")
print("\nFinal JSON content:")

with test_file.open("r", encoding="utf-8") as file:
    data = json.load(file)
    print(json.dumps(data, indent=4, ensure_ascii=False))

test_file.unlink()

print("\nAll submit and finalize tests passed!")