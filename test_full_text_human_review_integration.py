from slrresearch.agents.full_text_screening_agent import (
    FullTextScreeningAgent
)

from slrresearch.schemas.screening_criteria import ScreeningCriteria
from slrresearch.services.search.human_review_service import (
    HumanReviewService
)

class FakeLLMService:

    def generate(self, system_prompt, user_prompt, response_format):

        return {
            "article_title": "Agentic AI in Education",
            "decision": "uncertain",
            "justification": (
                "Agent autonomy is not sufficiently described."
            ),
            "matched_criteria": [],
            "exclusion_reasons": [],
            "evidence": [],
            "requires_human_validation": False
        }


chunks = [
    {
        "chunk_id": 1,
        "page_number": 4,
        "text": (
            "Artificial intelligence supports "
            "students in educational environments."
        )
    }
]

criteria = ScreeningCriteria(
    inclusion_criteria=[
        "Agentic AI education students"
    ],
    exclusion_criteria=[
        "Traditional chatbot without autonomy"
    ]
)

agent = FullTextScreeningAgent(
    llm_service=FakeLLMService()
)

result = agent.screen_article(
    article_title="Agentic AI in Education",
    chunks=chunks,
    criteria=criteria
)


# Test 1: Agent execution
assert result["status"] == "completed"
print("Test 1 passed: agent execution")


# Test 2: Review item created
assert result["review_item"] is not None
print("Test 2 passed: review item created")


# Test 3: AI decision preserved
assert result["review_item"]["ai_decision"] == "uncertain"
print("Test 3 passed: AI decision preserved")


# Test 4: Review status pending
assert result["review_item"]["review_status"] == "pending"
print("Test 4 passed: review status pending")


# Test 5: Human decision not assigned
assert result["review_item"]["human_decision"] is None
print("Test 5 passed: human decision not assigned")


# Test 6: Human validation required
assert result["result"].requires_human_validation is True
print("Test 6 passed: human validation required")


print("\nAll FullTextScreeningAgent human review integration tests passed!")