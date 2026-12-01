from pathlib import Path
import tempfile
import pymupdf

from slrresearch.services.search.pdf_validation_service import (
    PDFValidationService
)


def create_valid_pdf(path: Path):

    document = pymupdf.open()

    page = document.new_page()
    page.insert_text((100, 100), "Test PDF for SLRResearch")

    document.save(path)
    document.close()


def test_valid_pdf():

    with tempfile.TemporaryDirectory() as temp_dir:

        pdf_path = Path(temp_dir) / "valid.pdf"
        create_valid_pdf(pdf_path)

        validator = PDFValidationService()
        result = validator.validate_pdf(str(pdf_path))

        print("Test 1 result:", result)

        assert result["valid"] is True
        assert result["page_count"] == 1
        assert result["error"] is None

        print("Test 1 passed: valid PDF accepted")


def test_missing_file():

    validator = PDFValidationService()

    result = validator.validate_pdf("nonexistent_file.pdf")

    assert result["valid"] is False
    assert result["error"] == "PDF file does not exist"

    print("Test 2 passed: missing file rejected")


def test_small_file():

    with tempfile.TemporaryDirectory() as temp_dir:

        pdf_path = Path(temp_dir) / "small.pdf"
        pdf_path.write_bytes(b"%PDF-")

        validator = PDFValidationService(min_size_bytes=100)
        result = validator.validate_pdf(str(pdf_path))

        assert result["valid"] is False
        assert result["error"] == "PDF file is too small"

        print("Test 3 passed: small file rejected")


def test_invalid_header():

    with tempfile.TemporaryDirectory() as temp_dir:

        pdf_path = Path(temp_dir) / "invalid.pdf"
        pdf_path.write_bytes(b"NOTPDF" + b"x" * 200)

        validator = PDFValidationService()
        result = validator.validate_pdf(str(pdf_path))

        assert result["valid"] is False
        assert result["error"] == "Invalid PDF header"

        print("Test 4 passed: invalid header rejected")


def test_corrupted_pdf():

    with tempfile.TemporaryDirectory() as temp_dir:

        pdf_path = Path(temp_dir) / "corrupted.pdf"

        # Has a PDF header but is not a valid PDF structure
        pdf_path.write_bytes(b"%PDF-1.7\n" + b"x" * 200)

        validator = PDFValidationService()
        result = validator.validate_pdf(str(pdf_path))

        print("Test 5 result:", result)

        assert result["valid"] is False
        assert result["error"].startswith("PDF parsing error:")

        print("Test 5 passed: corrupted PDF rejected")


if __name__ == "__main__":

    test_valid_pdf()
    test_missing_file()
    test_small_file()
    test_invalid_header()
    test_corrupted_pdf()

    print("\nAll PDFValidationService tests passed!")