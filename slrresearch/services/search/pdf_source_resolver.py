from slrresearch.services.search.pdf_source_finder import PDFSourceFinder
from slrresearch.services.search.semantic_scholar_service import (
    SemanticScholarService
)
from slrresearch.services.search.crossref_service import CrossrefService


class PDFSourceResolver:

    def __init__(
        self,
        openalex_service=None,
        semantic_scholar_service=None,
        crossref_service=None
    ):

        self.openalex_service = (
            openalex_service or PDFSourceFinder()
        )

        self.semantic_scholar_service = (
            semantic_scholar_service or SemanticScholarService()
        )

        self.crossref_service = (
            crossref_service or CrossrefService()
        )

    def find_pdf_sources(self, doi: str) -> list[str]:

        if not doi:
            return []

        sources = []

        try:
            openalex_urls = self.openalex_service.find_pdf_sources(doi)
            if openalex_urls:
                sources.extend(openalex_urls)
        except Exception as e:
            print(f"OpenAlex resolver error: {e}")

        try:
            semantic_url = self.semantic_scholar_service.find_pdf(doi)
            if semantic_url:
                sources.append(semantic_url)
        except Exception as e:
            print(f"Semantic Scholar resolver error: {e}")

        try:
            crossref_urls = self.crossref_service.find_pdf_sources(doi)
            if crossref_urls:
                sources.extend(crossref_urls)
        except Exception as e:
            print(f"Crossref resolver error: {e}")

        unique_sources = list(dict.fromkeys(sources))

        return unique_sources