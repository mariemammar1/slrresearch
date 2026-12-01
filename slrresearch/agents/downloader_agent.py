import json
import re
import hashlib

from pathlib import Path
from urllib.parse import urlparse
from slrresearch.services.search.pdf_validation_service import (
    PDFValidationService
)
from slrresearch.schemas.download_result import DownloadResult
from slrresearch.services.search.pdf_source_resolver import PDFSourceResolver
from slrresearch.services.search.pdf_download_service import PDFDownloadService
class DownloaderAgent:

    def __init__(
        self,
        source_resolver=None,
        download_service=None,
        validation_service=None,
        screening_file="data/processed/screening_results.json",
        output_file="data/processed/download_results.json",
        source_finder=None,
    ):
        self.source_resolver = (
            source_resolver or source_finder or PDFSourceResolver()
        )

        self.download_service = (
            download_service or PDFDownloadService()
        )

        self.validation_service = (
            validation_service or PDFValidationService()
        )

        self.screening_file = Path(screening_file)
        self.output_file = Path(output_file)
    def process_article(self, article: dict) -> DownloadResult:

        title = article.get("title", "Unknown article")
        doi = article.get("doi")
        article_url = article.get("url")

        # Search for available PDF sources
        pdf_urls = self.source_resolver.find_pdf_sources(doi)

        # Add a direct PDF URL if available
        if article_url:
            parsed_url = urlparse(article_url)

            if parsed_url.path.lower().endswith(".pdf"):
                if article_url not in pdf_urls:
                    pdf_urls.insert(0, article_url)

        # No available source
        if not pdf_urls:
            return DownloadResult(
                title=title,
                doi=doi,
                article_url=article_url,
                status="unavailable",
                error_message="No accessible PDF source found"
            )

        # Generate a safe and unique filename
        safe_title = re.sub(r'[<>:"/\\|?*]', "", title)
        safe_title = re.sub(r"\s+", "_", safe_title).strip("_")
        article_id = hashlib.sha256(
            (doi or title).encode("utf-8")
        ).hexdigest()[:10]

        filename = f"{safe_title[:80]}_{article_id}.pdf"

        errors = []

        for pdf_url in pdf_urls:

            result = self.download_service.download_pdf(
                url=pdf_url,
                filename=filename
            )

            if result["status"] != "downloaded":
                errors.append(
                    result.get("error", "Unknown download error")
                )
                continue

            # Validate the downloaded PDF
            validation = self.validation_service.validate_pdf(
                result["pdf_path"]
            )

            if not validation["valid"]:

                errors.append(
                    f"PDF validation failed: {validation['error']}"
                )

                # Remove invalid PDF file
                pdf_path = Path(result["pdf_path"])

                if pdf_path.exists():
                    pdf_path.unlink()

                continue

            # Download and validation both succeeded
            return DownloadResult(
                title=title,
                doi=doi,
                article_url=article_url,
                status="downloaded",
                pdf_path=result["pdf_path"],
                source_url=result["source_url"]
            )

        return DownloadResult(
            title=title,
            doi=doi,
            article_url=article_url,
            status="failed",
            error_message="; ".join(errors)
        )
      
    def run(self) -> list[DownloadResult]:

        # Check input file
        if not self.screening_file.exists():
            raise FileNotFoundError(
                f"Screening file not found: {self.screening_file}"
            )

        # Load screening results
        with self.screening_file.open("r", encoding="utf-8") as file:
            screening_results = json.load(file)

        download_results = []

        # Process only included articles
        for index, item in enumerate(screening_results, start=1):

            decision = item.get("decision")

            if decision != "include":
                print(
                    f"Skipping article {index}: decision = {decision}"
                )
                continue

            article = item.get("article", {})

            print(
                f"\nDownloading article {index}: "
                f"{article.get('title', 'Unknown article')}"
            )

            try:
                result = self.process_article(article)

            except Exception as e:
                result = DownloadResult(
                    title=article.get("title", "Unknown article"),
                    doi=article.get("doi"),
                    article_url=article.get("url"),
                    status="failed",
                    error_message=str(e)
                )

            download_results.append(result)

            print(f"Status: {result.status}")

        # Save results
        self.output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with self.output_file.open("w", encoding="utf-8") as file:
            json.dump(
                [result.model_dump() for result in download_results],
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nDownload process completed.")
        print(f"Results saved to: {self.output_file}")

        return download_results