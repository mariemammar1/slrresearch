from slrresearch.agents.downloader_agent import DownloaderAgent
from slrresearch.services.search.pdf_source_resolver import PDFSourceResolver


# Fake source services
class FakeOpenAlex:

    def find_pdf_sources(self, doi):
        return [
            "https://example.com/openalex1.pdf",
            "https://example.com/openalex2.pdf"
        ]


class FakeSemanticScholar:

    def find_pdf(self, doi):
        return "https://example.com/semantic.pdf"


class FakeCrossref:

    def find_pdf_sources(self, doi):
        return [
            "https://example.com/crossref.pdf",
            "https://example.com/openalex1.pdf"
        ]
class FakeValidationService:

    def validate_pdf(self, pdf_path):
        return {
            "valid": True,
            "error": None,
            "page_count": 1
        }

# Fake PDF downloader
class FakeDownloadService:

    def __init__(self):
        self.attempted_urls = []

    def download_pdf(self, url, filename):

        self.attempted_urls.append(url)

        # Simulate first source failing
        if url == "https://example.com/openalex1.pdf":
            return {
                "status": "failed",
                "error": "Simulated download failure"
            }

        # Simulate second source succeeding
        return {
            "status": "downloaded",
            "pdf_path": f"data/raw/pdfs/{filename}",
            "source_url": url,
            "error": None
        }


def test_downloader_with_resolver():

    # Build the real Resolver with fake source services
    resolver = PDFSourceResolver(
        openalex_service=FakeOpenAlex(),
        semantic_scholar_service=FakeSemanticScholar(),
        crossref_service=FakeCrossref()
    )

    fake_download_service = FakeDownloadService()

    # Inject Resolver and fake downloader into the real DownloaderAgent
    agent = DownloaderAgent(
        source_resolver=resolver,
        download_service=fake_download_service,
        validation_service=FakeValidationService()
    )

    article = {
        "title": "Agentic AI in Education",
        "doi": "10.1234/test",
        "url": "https://example.com/article"
    }

    result = agent.process_article(article)

    print("\nIntegration test result:")
    print(result.model_dump())

    print("\nURLs attempted:")
    print(fake_download_service.attempted_urls)

    # Verify download succeeded
    assert result.status == "downloaded"

    # First source fails, second source succeeds
    assert fake_download_service.attempted_urls == [
        "https://example.com/openalex1.pdf",
        "https://example.com/openalex2.pdf"
    ]

    # Verify the successful source
    assert result.source_url == "https://example.com/openalex2.pdf"

    print("\nIntegration test passed!")


if __name__ == "__main__":
    test_downloader_with_resolver()