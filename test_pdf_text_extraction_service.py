import pymupdf
from tempfile import TemporaryDirectory
from pathlib import Path

from slrresearch.services.search.pdf_text_extraction_service import (
    PDFTextExtractionService
)


def create_test_pdf(filepath):

    document = pymupdf.open()

    page1 = document.new_page()
    page1.insert_text(
        (50, 50),
        "Agentic AI in Education - Introduction"
    )

    page2 = document.new_page()
    page2.insert_text(
        (50, 50),
        "Agentic AI in Education - Methodology"
    )

    document.save(filepath)
    document.close()


with TemporaryDirectory() as temp_dir:

    temp_path = Path(temp_dir)

    pdf_path = temp_path / "test_article.pdf"

    create_test_pdf(pdf_path)

    service = PDFTextExtractionService()

    # Test 1: Valid PDF
    result = service.extract_text(str(pdf_path))

    print("Test 1 result:")
    print(result)

    assert result["success"] is True
    assert result["page_count"] == 2
    assert len(result["pages"]) == 2

    assert result["pages"][0]["page_number"] == 1
    assert "Introduction" in result["pages"][0]["text"]

    assert result["pages"][1]["page_number"] == 2
    assert "Methodology" in result["pages"][1]["text"]

    print("Test 1 passed: text extracted page by page")

    # Test 2: Missing PDF
    missing_path = temp_path / "missing.pdf"

    result = service.extract_text(str(missing_path))

    assert result["success"] is False
    assert result["error"] == "PDF file does not exist"

    print("Test 2 passed: missing PDF handled")

print("\nAll PDFTextExtractionService tests passed!")