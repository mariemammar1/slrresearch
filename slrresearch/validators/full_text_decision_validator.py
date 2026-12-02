class FullTextDecisionValidator:

    @staticmethod
    def validate(result) -> list[str]:

        errors = []

        # Check INCLUDE decision
        if result.decision == "include":

            if not result.evidence:
                errors.append(
                    "Include decision requires supporting evidence."
                )

            if not result.matched_criteria:
                errors.append(
                    "Include decision requires matched criteria."
                )

        # Check EXCLUDE decision
        elif result.decision == "exclude":

            if not result.exclusion_reasons:
                errors.append(
                    "Exclude decision requires exclusion reasons."
                )

        # Check UNCERTAIN decision
        elif result.decision == "uncertain":

            if not result.justification.strip():
                errors.append(
                    "Uncertain decision requires a justification."
                )

        return errors