from typing import Any


class FullTextProcessingService:

    def __init__(
        self,
        chunk_size: int = 1500,
        overlap: int = 200
    ):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive")

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError(
                "overlap must be >= 0 and smaller than chunk_size"
            )

        self.chunk_size = chunk_size
        self.overlap = overlap

    def clean_text(self, text: str) -> str:

        # Normalize whitespace
        text = " ".join(text.split())

        return text.strip()

    def process_pages(self, extraction_result: dict) -> dict:

        if not extraction_result.get("success"):
            return {
                "success": False,
                "chunks": [],
                "error": extraction_result.get("error")
            }

        chunks = []

        for page in extraction_result.get("pages", []):

            page_number = page["page_number"]
            text = self.clean_text(page.get("text", ""))

            # Ignore empty pages
            if not text:
                continue

            start = 0
            step = self.chunk_size - self.overlap

            while start < len(text):

                end = start + self.chunk_size

                chunk_text = text[start:end]

                chunks.append({
                    "chunk_id": len(chunks) + 1,
                    "page_number": page_number,
                    "text": chunk_text
                })

                if end >= len(text):
                    break

                start += step

        return {
            "success": True,
            "chunks": chunks,
            "chunk_count": len(chunks),
            "error": None
        }