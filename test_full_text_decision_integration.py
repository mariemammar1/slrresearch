from slrresearch.agents.full_text_screening_agent import (
    FullTextScreeningAgent
)

from slrresearch.schemas.screening_criteria import ScreeningCriteria


class FakeLLMService:

    def generate(self, system_prompt, user_prompt, response_format):

        return {
            "article_title": "Agentic AI in Education",
            "decision": "include",
            "justification": "The article is relevant.",
            "matched_criteria": [],
            "exclusion_reasons": [],
            "evidence": [],
            "requires_human_validation": False
        }


chunks = [
    {
        "chunk_id": 1,
        "page_number": 4,
        "text": "Agentic AI systems support students."
    }
]

criteria = ScreeningCriteria(
    inclusion_criteria=["Agentic AI education"],
    exclusion_criteria=["Traditional chatbot"]
)

agent = FullTextScreeningAgent(
    llm_service=FakeLLMService()
)

result = agent.screen_article(
    article_title="Agentic AI in Education",
    chunks=chunks,
    criteria=criteria
)


# Test 1: Invalid decision detected
assert result["status"] == "invalid"
print("Test 1 passed: inconsistent decision detected")


# Test 2: Supporting evidence error
assert any(
    "supporting evidence" in error
    for error in result["errors"]
)
print("Test 2 passed: missing evidence detected")


# Test 3: Missing matched criteria
assert any(
    "matched criteria" in error
    for error in result["errors"]
)
print("Test 3 passed: missing matched criteria detected")


# Test 4: Human validation enforced
assert result["result"].requires_human_validation is True
print("Test 4 passed: human validation enforced")


# Test 5: Original decision preserved
assert result["result"].decision == "include"
print("Test 5 passed: original decision preserved")


print("\nAll FullTextScreeningAgent decision integration tests passed!")