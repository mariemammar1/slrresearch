from pathlib import Path

from slrresearch.services.search.human_review_service import HumanReviewService
from slrresearch.repositories.human_review_repository import HumanReviewRepository

test_file = Path("data/test_review_errors.json")

if test_file.exists():
    test_file.unlink()

repository = HumanReviewRepository(file_path=str(test_file))

review_item = {
    "article_title": "Agentic AI in Education",
    "ai_decision": "uncertain",
    "review_id": "test-review-005",
    "ai_justification": "Needs human verification.",
    "matched_criteria": [],
    "exclusion_reasons": [],
    "evidence": [],
    "review_status": "pending",
    "human_decision": None,
    "human_comment": None
}

repository.save(review_item)

# Test 1: first decision succeeds
HumanReviewService.submit_and_save_decision(
    review_item,
    "include",
    "Article accepted.",
    repository
)

print("Test 1 passed: first decision accepted")

# Test 2: duplicate decision rejected
try:
    HumanReviewService.submit_and_save_decision(
        review_item,
        "exclude",
        "Second decision.",
        repository
    )
    assert False, "Duplicate decision should be rejected"
except ValueError:
    print("Test 2 passed: duplicate decision rejected")

# Test 3: missing review rejected
missing_review = {
    **review_item,
    "review_id": "unknown-review-001",
    "article_title": "Unknown article",
    "review_status": "pending"
}

try:
    HumanReviewService.submit_and_save_decision(
        missing_review,
        "include",
        "Unknown article.",
        repository
    )
    assert False, "Missing review should be rejected"
except ValueError as error:
    assert "not found" in str(error).lower()
    print("Test 3 passed: missing review rejected")

test_file.unlink()

print("\nAll human review error tests passed!")