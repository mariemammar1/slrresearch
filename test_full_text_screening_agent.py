from slrresearch.agents.full_text_screening_agent import (
    FullTextScreeningAgent
)

from slrresearch.schemas.screening_criteria import ScreeningCriteria


class FakeLLMService:

    def __init__(self):
        self.called = False
        self.received_prompt = None
        self.received_schema = None

    def generate(
        self,
        system_prompt,
        user_prompt,
        response_format
    ):

        self.called = True
        self.received_prompt = user_prompt
        self.received_schema = response_format

        # Simulated LLM response
        return {
            "article_title": "Agentic AI in Education",
            "decision": "include",
            "justification": (
                "The article describes autonomous agents "
                "supporting students in education."
            ),
            "matched_criteria": [
                "Agentic AI education students"
            ],
            "exclusion_reasons": [],
            "evidence": [
                {
                    "criterion": "Agentic AI education students",
                    "page_number": 4,
                    "excerpt": (
                        "Agentic AI systems support students "
                        "in educational environments."
                    )
                }
            ],
            "requires_human_validation": True
        }


# Fake LLM
fake_llm = FakeLLMService()


# Criteria
criteria = ScreeningCriteria(
    inclusion_criteria=[
        "Agentic AI education students"
    ],
    exclusion_criteria=[
        "Traditional chatbot without autonomy"
    ]
)


# Simulated extracted article chunks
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
    },
    {
        "chunk_id": 3,
        "page_number": 10,
        "text": (
            "Traditional teaching methods are discussed."
        )
    }
]


# Create the agent
agent = FullTextScreeningAgent(
    llm_service=fake_llm
)


# Run full-text screening
result = agent.screen_article(
    article_title="Agentic AI in Education",
    chunks=chunks,
    criteria=criteria
)


# Test 1: Agent execution
assert result["status"] == "completed"

print("Test 1 passed: agent execution")


# Test 2: LLM was called
assert fake_llm.called is True

print("Test 2 passed: LLM called")


# Test 3: Prompt contains article title
assert "Agentic AI in Education" in fake_llm.received_prompt

print("Test 3 passed: article title in prompt")


# Test 4: Prompt contains inclusion criteria
assert "Agentic AI education students" in fake_llm.received_prompt

print("Test 4 passed: inclusion criteria in prompt")


# Test 5: Prompt contains retrieved evidence
assert (
    "Agentic AI systems support students"
    in fake_llm.received_prompt
)

print("Test 5 passed: evidence included in prompt")


# Test 6: Pydantic result
screening_result = result["result"]

assert screening_result.decision == "include"
assert screening_result.article_title == "Agentic AI in Education"
assert screening_result.requires_human_validation is True

print("Test 6 passed: Pydantic result")


# Test 7: Retrieved passages
retrieved = result["retrieved_passages"]

assert len(retrieved) > 0
assert any(
    passage["page_number"] == 4
    for passage in retrieved
)

print("Test 7 passed: passages retrieved")


# Test 8: Evidence
assert len(screening_result.evidence) == 1
assert screening_result.evidence[0].page_number == 4

print("Test 8 passed: structured evidence")


print("\nAll FullTextScreeningAgent tests passed!")