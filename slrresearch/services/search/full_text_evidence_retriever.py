import re


class FullTextEvidenceRetriever:

    def __init__(self, top_k: int = 5):

        if top_k <= 0:
            raise ValueError("top_k must be positive")

        self.top_k = top_k

    def tokenize(self, text: str) -> list[str]:

        # Convert to lowercase and extract words
        words = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())

        # Remove very short words
        words = [
            word for word in words
            if len(word) > 2
        ]

        return words

    def retrieve(
        self,
        chunks: list[dict],
        criterion: str
    ) -> list[dict]:

        criterion_words = set(self.tokenize(criterion))

        if not criterion_words:
            return []

        scored_chunks = []

        for chunk in chunks:

            chunk_words = self.tokenize(chunk["text"])

            if not chunk_words:
                continue

            chunk_word_set = set(chunk_words)

            # Calculate keyword overlap
            matched_words = criterion_words.intersection(
                chunk_word_set
            )

            score = len(matched_words) / len(criterion_words)

            if score > 0:

                scored_chunks.append({
                    "chunk_id": chunk["chunk_id"],
                    "page_number": chunk["page_number"],
                    "text": chunk["text"],
                    "score": score,
                    "matched_keywords": sorted(matched_words)
                })

        # Sort by score, highest first
        scored_chunks.sort(
            key=lambda chunk: chunk["score"],
            reverse=True
        )

        # Return only the Top-K chunks
        return scored_chunks[:self.top_k]