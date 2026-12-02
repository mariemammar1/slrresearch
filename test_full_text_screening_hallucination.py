from slrresearch.agents.full_text_screening_agent import (
    FullTextScreeningAgent
)

from slrresearch.schemas.screening_criteria import ScreeningCriteria


# Simulate an LLM that invents an evidence excerpt
class FakeLLMService:

    def generate(
        self,
        system_prompt,
        user_prompt,
        response_format
    ):

        return {
            "article_title": "Agentic AI in Education",
            "decision": "include",
            "justification": "The article supports the inclusion criteria.",
            "matched_criteria": [
                "Agentic AI education students"
            ],
            "exclusion_reasons": [],
            "evidence": [
                {
                    "criterion": "Agentic AI education students",
                    "page_number": 4,
                    "excerpt": (
                        "Agentic AI improves student grades by 90%."
                    )
                }
            ],
            "requires_human_validation": False
        }


# Original extracted article text
chunks = [
    {
        "chunk_id": 1,
        "page_number": 4,
        "text": (
            "Agentic AI systems support students "
            "in educational environments."
        )
    },
    {
        "chunk_id": 2,
        "page_number": 7,
        "text": (
            "Autonomous agents help learners "
            "complete educational tasks."
        )
    }
]


# Researcher screening criteria
criteria = ScreeningCriteria(
    inclusion_criteria=[
        "Agentic AI education students"
    ],
    exclusion_criteria=[
        "Traditional chatbot without autonomy"
    ]
)


# Create agent with simulated LLM
agent = FullTextScreeningAgent(
    llm_service=FakeLLMService()
)


# Execute full-text screening
result = agent.screen_article(
    article_title="Agentic AI in Education",
    chunks=chunks,
    criteria=criteria
)


# Test 1: Agent execution
assert result["status"] == "invalid"
print("Test 1 passed: hallucinated evidence detected")


# Test 2: Error returned
assert len(result["errors"]) > 0
print("Test 2 passed: validation error returned")


# Test 3: Fake excerpt rejected
assert any(
    "Evidence excerpt not found" in error
    for error in result["errors"]
)
print("Test 3 passed: fabricated excerpt rejected")


# Test 4: LLM decision preserved for review
assert result["result"].decision == "include"
print("Test 4 passed: original LLM decision preserved")


# Test 5: Human validation enforced
assert result["result"].requires_human_validation is True
print("Test 5 passed: human validation enforced")


# Test 6: Retrieved passages retained
assert len(result["retrieved_passages"]) > 0
print("Test 6 passed: retrieved passages retained")


print("\nAll hallucination detection tests passed!")