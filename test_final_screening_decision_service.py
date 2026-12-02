from slrresearch.services.search.final_screening_decision_service import (
    FinalScreeningDecisionService
)

# Test 1: pending review
review = {
    "ai_decision": "include",
    "human_decision": None,
    "review_status": "pending"
}

result = FinalScreeningDecisionService.determine_final_decision(review)

assert result["final_decision"] is None
assert result["final_status"] == "pending"

print("Test 1 passed: pending review")

# Test 2: human confirms AI decision
review = {
    "ai_decision": "include",
    "human_decision": "include",
    "review_status": "reviewed"
}

result = FinalScreeningDecisionService.determine_final_decision(review)

assert result["final_decision"] == "include"
assert result["final_status"] == "finalized"

print("Test 2 passed: human confirms AI decision")

# Test 3: human overrides AI decision
review = {
    "ai_decision": "include",
    "human_decision": "exclude",
    "review_status": "reviewed"
}

result = FinalScreeningDecisionService.determine_final_decision(review)

assert result["ai_decision"] == "include"
assert result["final_decision"] == "exclude"

print("Test 3 passed: human overrides AI decision")

# Test 4: uncertain AI decision
review = {
    "ai_decision": "uncertain",
    "human_decision": "include",
    "review_status": "reviewed"
}

result = FinalScreeningDecisionService.determine_final_decision(review)

assert result["final_decision"] == "include"

print("Test 4 passed: human resolves uncertain decision")

print("\nAll final screening decision tests passed!")