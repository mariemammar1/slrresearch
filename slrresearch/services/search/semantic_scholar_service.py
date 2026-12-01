
import json
import os
import urllib.request
import urllib.error


class SemanticScholarService:

    def __init__(self):
        self.api_key = os.getenv("SEMANTIC_SCHOLAR_API_KEY")

    def find_pdf(self, doi: str) -> str | None:

        if not doi:
            return None

        doi = doi.strip()

        if doi.lower().startswith("https://doi.org/"):
            doi = doi[len("https://doi.org/"):]

        endpoint = (
            f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}"
            "?fields=title,openAccessPdf,externalIds"
        )

        headers = {
            "User-Agent": "SLRResearch/1.0"
        }

        if self.api_key:
            headers["x-api-key"] = self.api_key

        request = urllib.request.Request(
            endpoint,
            headers=headers
        )

        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                data = json.loads(
                    response.read().decode("utf-8")
                )

            pdf_data = data.get("openAccessPdf")

            if pdf_data:
                pdf_url = pdf_data.get("url")

                if pdf_url:
                    return pdf_url

            return None

        except urllib.error.HTTPError as e:
            if e.code == 429:
                print("Semantic Scholar rate limit reached (429).")

            else:
                print(f"Semantic Scholar HTTP error: {e.code}")

            return None

        except urllib.error.URLError as e:
            print(f"Semantic Scholar connection error: {e.reason}")
            return None

        except Exception as e:
            print(f"Semantic Scholar error: {e}")
            return None
