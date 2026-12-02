from slrresearch.services.llm_service import LLMService

from slrresearch.services.search.full_text_evidence_retriever import (
    FullTextEvidenceRetriever
)
from slrresearch.validators.full_text_decision_validator import (
    FullTextDecisionValidator
)
from slrresearch.repositories.human_review_repository import HumanReviewRepository
from slrresearch.schemas.screening_criteria import ScreeningCriteria

from slrresearch.schemas.full_text_screening_result import (
    FullTextScreeningResult
)

from slrresearch.prompts.full_text_screening_prompts import SYSTEM_PROMPT

from slrresearch.validators.full_text_screening_validator import (
    FullTextScreeningValidator
)
from slrresearch.services.search.human_review_service import (
    HumanReviewService
)

class FullTextScreeningAgent:

    def __init__(self, llm_service=None, retriever=None, review_repository=None):

        self.llm = llm_service or LLMService()

        self.retriever = retriever or FullTextEvidenceRetriever(
            top_k=5
        )
        self.review_repository = (
                review_repository or HumanReviewRepository()
            )

    def screen_article(
        self,
        article_title: str,
        chunks: list[dict],
        criteria: ScreeningCriteria
    ) -> dict:

        retrieved_passages = []

        # Retrieve passages for inclusion criteria
        for criterion in criteria.inclusion_criteria:

            passages = self.retriever.retrieve(
                chunks=chunks,
                criterion=criterion
            )

            retrieved_passages.extend(passages)

        # Retrieve passages for exclusion criteria
        for criterion in criteria.exclusion_criteria:

            passages = self.retriever.retrieve(
                chunks=chunks,
                criterion=criterion
            )

            retrieved_passages.extend(passages)

        # Remove duplicate chunks
        unique_passages = {}

        for passage in retrieved_passages:
            unique_passages[passage["chunk_id"]] = passage

        retrieved_passages = list(unique_passages.values())

        # Prepare evidence context
        evidence_context = "\n\n".join(
            f"""
            CHUNK ID: {passage['chunk_id']}
            PAGE: {passage['page_number']}
            TEXT:
            {passage['text']}
            """
            for passage in retrieved_passages
        )

        # Build LLM prompt
        user_prompt = f"""
        Screen the following scientific article using
        its full-text evidence.

        ARTICLE TITLE:
        {article_title}

        INCLUSION CRITERIA:
        {criteria.inclusion_criteria}

        EXCLUSION CRITERIA:
        {criteria.exclusion_criteria}

        RETRIEVED ARTICLE PASSAGES:
        {evidence_context}

        Evaluate the article using only the provided passages.

        Return the screening result in the required JSON format.
        """

        # Call LLM
        raw_result = self.llm.generate(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            response_format=FullTextScreeningResult.model_json_schema()
        )

        # Validate response structure with Pydantic
        result = FullTextScreeningResult.model_validate(raw_result)

        # Human validation is always required
        result.requires_human_validation = True

        # Validate evidence authenticity
        evidence_errors = FullTextScreeningValidator.validate(
            result=result,
            chunks=chunks
        )

        # Validate decision consistency
        decision_errors = FullTextDecisionValidator.validate(
            result=result
        )

        # Combine all validation errors
        errors = evidence_errors + decision_errors
        review_item = HumanReviewService.create_review_item(
    article_title=article_title,
    screening_result=result
)
        self.review_repository.save(review_item)
        # Return invalid result if evidence verification fails
        if errors:

            return {
                "status": "invalid",
                "errors": errors,
                "result": result,
                "retrieved_passages": retrieved_passages,
                "review_item": review_item
            }

        return {
            "status": "completed",
            "errors": [],
            "result": result,
            "retrieved_passages": retrieved_passages,
            "review_item": review_item
        }