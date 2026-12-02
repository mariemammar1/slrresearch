class FinalScreeningDecisionService:

    @staticmethod
    def determine_final_decision(review_item: dict) -> dict:

        ai_decision = review_item["ai_decision"]
        human_decision = review_item["human_decision"]
        review_status = review_item["review_status"]

        # No human validation yet
        if review_status != "reviewed" or human_decision is None:
            return {
                "ai_decision": ai_decision,
                "human_decision": None,
                "final_decision": None,
                "final_status": "pending"
            }

        # Human decision becomes the final decision
        return {
            "ai_decision": ai_decision,
            "human_decision": human_decision,
            "final_decision": human_decision,
            "final_status": "finalized"
        }