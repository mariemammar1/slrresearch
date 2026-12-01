
from slrresearch.agents.downloader_agent import DownloaderAgent
from slrresearch.services.search.pdf_source_resolver import PDFSourceResolver


# Fake PDF sources
class FakeOpenAlex:

    def find_pdf_sources(self, doi):
        return ["https://example.com/invalid.pdf"]


class FakeSemanticScholar:

    def find_pdf(self, doi):
        return "https://example.com/valid.pdf"


class FakeCrossref:

    def find_pdf_sources(self, doi):
        return []


# Fake download service
class FakeDownloadService:

    def __init__(self):
        self.attempted_urls = []

    def download_pdf(self, url, filename):

        self.attempted_urls.append(url)

        return {
            "status": "downloaded",
            "pdf_path": f"data/raw/pdfs/{filename}",
            "source_url": url,
            "error": None
        }


# Fake validation service
class FakeValidationService:

    def __init__(self):
        self.validation_count = 0

    def validate_pdf(self, pdf_path):

        self.validation_count += 1

        if self.validation_count == 1:
            return {
                "valid": False,
                "error": "Corrupted PDF file",
                "page_count": None
            }

        return {
            "valid": True,
            "error": None,
            "page_count": 5
        }


# Create resolver with fake services
resolver = PDFSourceResolver(
    openalex_service=FakeOpenAlex(),
    semantic_scholar_service=FakeSemanticScholar(),
    crossref_service=FakeCrossref()
)

download_service = FakeDownloadService()

agent = DownloaderAgent(
    source_resolver=resolver,
    download_service=download_service,
    validation_service=FakeValidationService()
)

# Test article
article = {
    "title": "Agentic AI in Education",
    "doi": "10.1234/test",
    "url": "https://example.com/article"
}

# Execute
result = agent.process_article(article)

print("Validation integration result:")
print(result.model_dump())

print("\nURLs attempted:")
print(download_service.attempted_urls)

# Assertions
assert result.status == "downloaded"

assert result.source_url == "https://example.com/valid.pdf"

assert len(download_service.attempted_urls) == 2

assert download_service.attempted_urls[0] == "https://example.com/invalid.pdf"

assert download_service.attempted_urls[1] == "https://example.com/valid.pdf"

print("\nValidation integration test passed!")
