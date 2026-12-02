class FullTextScreeningValidator:

    @staticmethod
    def validate(result, chunks: list[dict]) -> list[str]:

        errors = []

        for evidence in result.evidence:

            # Check 1: Verify that the page exists
            page_chunks = [
                chunk for chunk in chunks
                if chunk["page_number"] == evidence.page_number
            ]

            if not page_chunks:
                errors.append(
                    f"Page {evidence.page_number} does not exist "
                    f"in the extracted article."
                )
                continue

            # Check 2: Verify that the excerpt exists
            page_text = " ".join(
                chunk["text"] for chunk in page_chunks
            )

            if evidence.excerpt.strip() not in page_text:
                errors.append(
                    f"Evidence excerpt not found on "
                    f"page {evidence.page_number}."
                )

        return errors