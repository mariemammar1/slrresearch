
from pathlib import Path
from tempfile import TemporaryDirectory

from slrresearch.agents.downloader_agent import DownloaderAgent


class FakeSourceResolver:

    def find_pdf_sources(self, doi):
        return [
            "https://example.com/invalid.pdf",
            "https://example.com/valid.pdf"
        ]


class FakeDownloadService:

    def __init__(self, output_dir):
        self.output_dir = Path(output_dir)
        self.attempted_urls = []

    def download_pdf(self, url, filename):

        self.attempted_urls.append(url)

        suffix = "invalid" if "invalid" in url else "valid"

        pdf_path = self.output_dir / f"{suffix}_{filename}"

        # Create a real temporary file
        pdf_path.write_bytes(b"fake PDF content")

        return {
            "status": "downloaded",
            "pdf_path": str(pdf_path),
            "source_url": url,
            "error": None
        }


class FakeValidationService:

    def __init__(self):
        self.validation_count = 0

    def validate_pdf(self, pdf_path):

        self.validation_count += 1

        if self.validation_count == 1:
            return {
                "valid": False,
                "error": "Corrupted PDF",
                "page_count": None
            }

        return {
            "valid": True,
            "error": None,
            "page_count": 5
        }


with TemporaryDirectory() as temp_dir:

    download_service = FakeDownloadService(temp_dir)

    agent = DownloaderAgent(
        source_resolver=FakeSourceResolver(),
        download_service=download_service,
        validation_service=FakeValidationService()
    )

    article = {
        "title": "Agentic AI in Education",
        "doi": "10.1234/test",
        "url": "https://example.com/article"
    }

    result = agent.process_article(article)

    print("Result:")
    print(result.model_dump())

    print("\nURLs attempted:")
    print(download_service.attempted_urls)

    files = list(Path(temp_dir).glob("*.pdf"))

    print("\nRemaining PDF files:")
    print(files)

    assert result.status == "downloaded"

    assert result.source_url == "https://example.com/valid.pdf"

    assert len(download_service.attempted_urls) == 2

    assert len(files) == 1

    assert files[0].name.startswith("valid_")

    print("\nCleanup test passed!")
