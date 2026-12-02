import json
from pathlib import Path
from slrresearch.services.search.final_screening_decision_service import (
    FinalScreeningDecisionService
)

class HumanReviewRepository:

    def __init__(self, file_path="data/human_reviews.json"):

        self.file_path = Path(file_path)

        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.file_path.exists():
            self.save_all([])

    def save_all(self, reviews: list[dict]) -> None:

        with self.file_path.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                reviews,
                file,
                indent=4,
                ensure_ascii=False
            )

    def get_all(self) -> list[dict]:

        with self.file_path.open(
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def save(self, review_item: dict) -> None:

        reviews = self.get_all()

        reviews.append(review_item)

        self.save_all(reviews)
    def update(self, updated_review: dict) -> bool:
      reviews = self.get_all()

      for index, review in enumerate(reviews):
          if review["review_id"] == updated_review["review_id"]:
              reviews[index] = updated_review
              self.save_all(reviews)
              return True

      return False
    def update_final_decision(self, review_id: str) -> bool:
      reviews = self.get_all()

      for review in reviews:
          if review["review_id"] == review_id:

              final_result = (
                  FinalScreeningDecisionService.determine_final_decision(
                      review
                  )
              )

              review.update(final_result)

              self.save_all(reviews)
              return True

      return False