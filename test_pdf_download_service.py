from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
from urllib.error import HTTPError

from slrresearch.services.search.pdf_download_service import PDFDownloadService


class FakeResponse:

    def __init__(self, content):
        self.content = content

    def read(self, size=-1):
        return self.content

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        return False


# Use a temporary directory for testing
with TemporaryDirectory() as temp_dir:

    service = PDFDownloadService(output_dir=temp_dir)

    # Test 1: Valid PDF
    fake_pdf = b"%PDF-1.4\nFake PDF content"

    with patch(
        "urllib.request.urlopen",
        return_value=FakeResponse(fake_pdf)
    ):
        result = service.download_pdf(
            url="https://example.com/article.pdf",
            filename="article.pdf"
        )

    print("Test 1: Valid PDF")
    print(result)

    assert result["status"] == "downloaded"
    assert Path(result["pdf_path"]).exists()


    # Test 2: Invalid PDF content
    fake_html = b"<html>Access denied</html>"

    with patch(
        "urllib.request.urlopen",
        return_value=FakeResponse(fake_html)
    ):
        result2 = service.download_pdf(
            url="https://example.com/article",
            filename="invalid.pdf"
        )

    print("\nTest 2: Invalid content")
    print(result2)

    assert result2["status"] == "failed"


    # Test 3: HTTP 404 error
    with patch(
        "urllib.request.urlopen",
        side_effect=HTTPError(
            url="https://example.com/missing.pdf",
            code=404,
            msg="Not Found",
            hdrs=None,
            fp=None
        )
    ):
        result3 = service.download_pdf(
            url="https://example.com/missing.pdf",
            filename="missing.pdf"
        )

    print("\nTest 3: HTTP error")
    print(result3)

    assert result3["status"] == "failed"


print("\nAll tests passed!")