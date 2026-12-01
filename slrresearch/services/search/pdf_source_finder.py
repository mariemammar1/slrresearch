import json
import os
import urllib.request
import urllib.error


class PDFSourceFinder:

    def __init__(self):
        self.api_key = os.getenv("OPENALEX_API_KEY")

    def find_pdf_sources(self, doi: str) -> list[str]:

        if not doi:
            return []

        doi = doi.strip()

        if doi.lower().startswith("https://doi.org/"):
            doi = doi[len("https://doi.org/"):]

        endpoint = f"https://api.openalex.org/works/doi:{doi}"

        if self.api_key:
            endpoint += f"?api_key={self.api_key}"

        request = urllib.request.Request(
            endpoint,
            headers={"User-Agent": "SLRResearch/1.0"}
        )

        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                data = json.loads(response.read().decode("utf-8"))

            urls = []

            # First, check the best Open Access location
            best_location = data.get("best_oa_location")

            if best_location:
                pdf_url = best_location.get("pdf_url")

                if pdf_url:
                    urls.append(pdf_url)

            # Then, check all available locations
            locations = data.get("locations", [])

            for location in locations:
                pdf_url = location.get("pdf_url")

                if pdf_url and pdf_url not in urls:
                    urls.append(pdf_url)

            return urls

        except urllib.error.HTTPError as e:
            print(f"OpenAlex HTTP error: {e.code}")
            return []

        except urllib.error.URLError as e:
            print(f"OpenAlex connection error: {e.reason}")
            return []

        except Exception as e:
            print(f"OpenAlex error: {e}")
            return []