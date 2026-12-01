from pathlib import Path
import pymupdf


class PDFValidationService:

    def __init__(self, min_size_bytes=100):
        self.min_size_bytes = min_size_bytes

    def validate_pdf(self, pdf_path: str) -> dict:

        filepath = Path(pdf_path)

        # Check 1: File exists
        if not filepath.exists():
            return {
                "valid": False,
                "error": "PDF file does not exist",
                "page_count": None
            }

        # Check 2: File size
        file_size = filepath.stat().st_size

        if file_size < self.min_size_bytes:
            return {
                "valid": False,
                "error": "PDF file is too small",
                "page_count": None
            }

        # Check 3: PDF header
        try:
            with filepath.open("rb") as file:
                header = file.read(5)

            if header != b"%PDF-":
                return {
                    "valid": False,
                    "error": "Invalid PDF header",
                    "page_count": None
                }

        except OSError as e:
            return {
                "valid": False,
                "error": f"File reading error: {e}",
                "page_count": None
            }

        # Check 4, 5 and 6: Parse PDF, encryption, page count
        try:
            document = pymupdf.open(filepath)

            if document.is_encrypted or document.needs_pass:
                document.close()

                return {
                    "valid": False,
                    "error": "PDF is encrypted or password protected",
                    "page_count": None
                }

            page_count = document.page_count

            if page_count == 0:
                document.close()

                return {
                    "valid": False,
                    "error": "PDF contains no pages",
                    "page_count": 0
                }

            document.close()

            return {
                "valid": True,
                "error": None,
                "page_count": page_count
            }

        except Exception as e:
            return {
                "valid": False,
                "error": f"PDF parsing error: {e}",
                "page_count": None
            }