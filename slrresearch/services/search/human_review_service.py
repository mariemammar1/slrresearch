from typing import Literal
from slrresearch.repositories.human_review_repository import (
    HumanReviewRepository
)
import uuid
class HumanReviewService:

    @staticmethod
    def create_review_item(
        article_title: str,
        screening_result
    ) -> dict:

        return {
            "article_title": article_title,
            "review_id": str(uuid.uuid4()),
            "ai_decision": screening_result.decision,
            "ai_justification": screening_result.justification,
            "matched_criteria": screening_result.matched_criteria,
            "exclusion_reasons": screening_result.exclusion_reasons,
            "evidence": [
                evidence.model_dump()
                for evidence in screening_result.evidence
            ],
            "review_status": "pending",
            "human_decision": None,
            "human_comment": None,
            "final_decision": None,
            "final_status": "pending"
        }

    @staticmethod
    def submit_decision(
        review_item: dict,
        human_decision: Literal[
            "include",
            "exclude",
            "uncertain"
        ],
        human_comment: str = ""
    ) -> dict:

        if review_item["review_status"] != "pending":
            raise ValueError(
                "This review item has already been reviewed."
            )

        review_item["human_decision"] = human_decision
        review_item["human_comment"] = human_comment
        review_item["review_status"] = "reviewed"

        return review_item

    @staticmethod
    def submit_and_save_decision(
        review_item: dict,
        human_decision: Literal["include", "exclude", "uncertain"],
        human_comment: str = "",
        repository=None
    ) -> dict:

        if repository is None:
            repository = HumanReviewRepository()

        updated_review = HumanReviewService.submit_decision(
            review_item=review_item,
            human_decision=human_decision,
            human_comment=human_comment
        )

        success = repository.update(updated_review)

        if not success:
            raise ValueError("Review item not found in repository.")

        return updated_review
    @staticmethod
    def submit_and_finalize_decision(
      review_item: dict,
      human_decision: Literal["include", "exclude", "uncertain"],
      human_comment: str = "",
      repository=None
  ) -> dict:

      if repository is None:
          repository = HumanReviewRepository()

      updated_review = HumanReviewService.submit_decision(
          review_item=review_item,
          human_decision=human_decision,
          human_comment=human_comment
      )

      success = repository.update(updated_review)

      if not success:
          raise ValueError("Review item not found in repository.")

      success = repository.update_final_decision(
          review_id=updated_review["review_id"]
      )

      if not success:
          raise ValueError("Could not save final screening decision.")

      reviews = repository.get_all()

      return next(
          review
          for review in reviews
          if review["review_id"] == updated_review["review_id"]
      )