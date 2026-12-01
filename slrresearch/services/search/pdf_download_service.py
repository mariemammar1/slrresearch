import urllib.request
import urllib.error
from pathlib import Path


class PDFDownloadService:

    def __init__(self, output_dir="data/raw/pdfs"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def download_pdf(self, url: str, filename: str) -> dict:

        try:
            request = urllib.request.Request(
                url,
                headers={
                    "User-Agent": "SLRResearch/1.0"
                }
            )

            with urllib.request.urlopen(request, timeout=20) as response:
                content = response.read(50 * 1024 * 1024 + 1)

            # Check maximum file size (50 MB)
            if len(content) > 50 * 1024 * 1024:
                return {
                    "status": "failed",
                    "error": "PDF exceeds the 50 MB limit"
                }

            # Verify PDF signature
            if not content.startswith(b"%PDF-"):
                return {
                    "status": "failed",
                    "error": "The downloaded content is not a valid PDF"
                }

            filepath = self.output_dir / filename

            filepath.write_bytes(content)

            return {
                "status": "downloaded",
                "pdf_path": str(filepath),
                "source_url": url,
                "error": None
            }

        except urllib.error.HTTPError as e:
            return {
                "status": "failed",
                "error": f"HTTP error: {e.code}"
            }

        except urllib.error.URLError as e:
            return {
                "status": "failed",
                "error": f"URL error: {e.reason}"
            }

        except TimeoutError:
            return {
                "status": "failed",
                "error": "Download timeout"
            }

        except Exception as e:
            return {
                "status": "failed",
                "error": str(e)
            }