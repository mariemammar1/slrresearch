from slrresearch.schemas.full_text_screening_result import (
    FullTextScreeningResult
)

from slrresearch.validators.full_text_decision_validator import (
    FullTextDecisionValidator
)


# Test 1: Valid include decision

valid_include = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="include",
    justification="The article satisfies the inclusion criterion.",
    matched_criteria=["Agentic AI education"],
    evidence=[
        {
            "criterion": "Agentic AI education",
            "page_number": 4,
            "excerpt": "Agentic AI systems support students."
        }
    ]
)

errors = FullTextDecisionValidator.validate(valid_include)

assert errors == []
print("Test 1 passed: valid include decision")


# Test 2: Include without evidence

invalid_include = FullTextScreeningResult(
    article_title="Agentic AI in Education",
    decision="include",
    justification="The article is relevant.",
    matched_criteria=["Agentic AI education"],
    evidence=[]
)

errors = FullTextDecisionValidator.validate(invalid_include)

assert any("supporting evidence" in error for error in errors)
print("Test 2 passed: include without evidence rejected")


# Test 3: Exclude without exclusion reason

invalid_exclude = FullTextScreeningResult(
    article_title="Traditional Chatbots",
    decision="exclude",
    justification="The article is not relevant.",
    exclusion_reasons=[]
)

errors = FullTextDecisionValidator.validate(invalid_exclude)

assert any("exclusion reasons" in error for error in errors)
print("Test 3 passed: exclude without reason rejected")


# Test 4: Uncertain without justification

invalid_uncertain = FullTextScreeningResult(
    article_title="AI in Education",
    decision="uncertain",
    justification="   "
)

errors = FullTextDecisionValidator.validate(invalid_uncertain)

assert any("justification" in error for error in errors)
print("Test 4 passed: uncertain without justification rejected")


print("\nAll FullTextDecisionValidator tests passed!")