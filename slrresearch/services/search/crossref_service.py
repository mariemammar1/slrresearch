
import json
import urllib.request
import urllib.error


class CrossrefService:

    def find_pdf_sources(self, doi: str) -> list[str]:

        if not doi:
            return []

        doi = doi.strip()

        if doi.lower().startswith("https://doi.org/"):
            doi = doi[len("https://doi.org/"):]

        if doi.lower().startswith("http://doi.org/"):
            doi = doi[len("http://doi.org/"):]

        endpoint = (
            f"https://api.crossref.org/works/{doi}"
        )

        request = urllib.request.Request(
            endpoint,
            headers={
                "User-Agent": "SLRResearch/1.0 (mailto:slrresearch@example.com)"
            }
        )

        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                data = json.loads(
                    response.read().decode("utf-8")
                )

            work = data.get("message", {})
            links = work.get("link", [])

            pdf_urls = []

            for link in links:
                content_type = link.get("content-type", "")
                url = link.get("URL")

                if url and "pdf" in content_type.lower():
                    pdf_urls.append(url)

            return list(dict.fromkeys(pdf_urls))

        except urllib.error.HTTPError as e:
            print(f"Crossref HTTP error: {e.code}")
            return []

        except urllib.error.URLError as e:
            print(f"Crossref connection error: {e.reason}")
            return []

        except Exception as e:
            print(f"Crossref error: {e}")
            return []
