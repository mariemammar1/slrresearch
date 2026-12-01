import json
from pathlib import Path
from tempfile import TemporaryDirectory

from slrresearch.agents.downloader_agent import DownloaderAgent


class FakeSourceFinder:

    def find_pdf_sources(self, doi):
        if doi == "10.1234/success":
            return ["https://example.com/article.pdf"]

        if doi == "10.1234/failure":
            return ["https://example.com/missing.pdf"]

        return []
class FakeValidationService:

    def validate_pdf(self, pdf_path):
        return {
            "valid": True,
            "error": None,
            "page_count": 1
        }


class FakeDownloadService:

    def download_pdf(self, url, filename):

        if "article.pdf" in url:
            return {
                "status": "downloaded",
                "pdf_path": f"data/raw/pdfs/{filename}",
                "source_url": url,
                "error": None
            }

        return {
            "status": "failed",
            "error": "HTTP error: 404"
        }


with TemporaryDirectory() as temp_dir:

    temp_path = Path(temp_dir)

    screening_file = temp_path / "screening_results.json"
    output_file = temp_path / "download_results.json"

    screening_data = [
        {
            "article": {
                "title": "Successful article",
                "doi": "10.1234/success",
                "url": "https://example.com/article"
            },
            "decision": "include"
        },
        {
            "article": {
                "title": "Uncertain article",
                "doi": "10.1234/uncertain"
            },
            "decision": "uncertain"
        },
        {
            "article": {
                "title": "Excluded article",
                "doi": "10.1234/excluded"
            },
            "decision": "exclude"
        },
        {
            "article": {
                "title": "Failed article",
                "doi": "10.1234/failure"
            },
            "decision": "include"
        }
    ]

    screening_file.write_text(
        json.dumps(screening_data),
        encoding="utf-8"
    )

    agent = DownloaderAgent(
        source_finder=FakeSourceFinder(),
        download_service=FakeDownloadService(),
        validation_service=FakeValidationService(),
        screening_file=screening_file,
        output_file=output_file
    )

    results = agent.run()

    print("\nTest results:")

    for result in results:
        print(result.model_dump())

    assert len(results) == 2

    assert results[0].status == "downloaded"
    assert results[1].status == "failed"

    saved_results = json.loads(
        output_file.read_text(encoding="utf-8")
    )

    assert len(saved_results) == 2

    print("\nAll DownloaderAgent tests passed!")