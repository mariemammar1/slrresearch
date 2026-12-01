import json
from unittest.mock import patch

from slrresearch.services.search.crossref_service import CrossrefService


class FakeResponse:

    def __init__(self, data):
        self.data = data

    def read(self):
        return json.dumps(self.data).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        pass


def test_find_pdf_sources():

    fake_data = {
        "message": {
            "link": [
                {
                    "URL": "https://example.com/article.pdf",
                    "content-type": "application/pdf"
                },
                {
                    "URL": "https://example.com/article.html",
                    "content-type": "text/html"
                },
                {
                    "URL": "https://example.com/another.pdf",
                    "content-type": "application/pdf"
                },
                {
                    "URL": "https://example.com/article.pdf",
                    "content-type": "application/pdf"
                }
            ]
        }
    }

    service = CrossrefService()

    with patch(
        "urllib.request.urlopen",
        return_value=FakeResponse(fake_data)
    ):

        result = service.find_pdf_sources("10.1234/test")

    print("Test 1 result:", result)

    assert len(result) == 2
    assert "https://example.com/article.pdf" in result
    assert "https://example.com/another.pdf" in result
    assert "https://example.com/article.html" not in result

    print("Test 1 passed: PDF links extracted and duplicates removed")


def test_empty_doi():

    service = CrossrefService()

    result = service.find_pdf_sources("")

    assert result == []

    print("Test 2 passed: empty DOI handled")


def test_no_pdf_links():

    fake_data = {
        "message": {
            "link": [
                {
                    "URL": "https://example.com/article.html",
                    "content-type": "text/html"
                }
            ]
        }
    }

    service = CrossrefService()

    with patch(
        "urllib.request.urlopen",
        return_value=FakeResponse(fake_data)
    ):

        result = service.find_pdf_sources("10.1234/test")

    assert result == []

    print("Test 3 passed: no PDF links handled")


def test_http_error():

    import urllib.error

    service = CrossrefService()

    with patch(
        "urllib.request.urlopen",
        side_effect=urllib.error.HTTPError(
            url="https://api.crossref.org/works/10.1234/test",
            code=404,
            msg="Not Found",
            hdrs=None,
            fp=None
        )
    ):

        result = service.find_pdf_sources("10.1234/test")

    assert result == []

    print("Test 4 passed: HTTP error handled")


if __name__ == "__main__":

    test_find_pdf_sources()
    test_empty_doi()
    test_no_pdf_links()
    test_http_error()

    print("\nAll CrossrefService tests passed!")