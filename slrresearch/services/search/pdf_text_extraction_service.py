from pathlib import Path
import pymupdf


class PDFTextExtractionService:

    def extract_text(self, pdf_path: str) -> dict:

        filepath = Path(pdf_path)

        # Check if the PDF exists
        if not filepath.exists():
            return {
                "success": False,
                "file_name": filepath.name,
                "page_count": 0,
                "pages": [],
                "error": "PDF file does not exist"
            }

        pages = []

        try:
            # Open the PDF
            with pymupdf.open(filepath) as document:

                # Extract text page by page
                for page_index, page in enumerate(document):

                    text = page.get_text(sort=True)

                    pages.append({
                        "page_number": page_index + 1,
                        "text": text.strip()
                    })

                return {
                    "success": True,
                    "file_name": filepath.name,
                    "page_count": len(document),
                    "pages": pages,
                    "error": None
                }

        except Exception as e:

            return {
                "success": False,
                "file_name": filepath.name,
                "page_count": 0,
                "pages": [],
                "error": f"PDF text extraction error: {e}"
            }