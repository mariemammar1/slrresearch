
import json
from unittest.mock import patch
from urllib.error import HTTPError
from io import BytesIO

from slrresearch.services.search.semantic_scholar_service import (
    SemanticScholarService
)


# Test 1: Semantic Scholar retourne un PDF
fake_response_data = {
    "title": "Agentic AI in Education",
    "openAccessPdf": {
        "url": "https://example.com/article.pdf",
        "status": "GREEN"
    },
    "externalIds": {
        "DOI": "10.1234/test"
    }
}


class FakeResponse:

    def __init__(self, data):
        self.data = data

    def read(self):
        return json.dumps(self.data).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False


service = SemanticScholarService()

with patch(
    "urllib.request.urlopen",
    return_value=FakeResponse(fake_response_data)
):
    result = service.find_pdf("10.1234/test")

assert result == "https://example.com/article.pdf"
print("Test 1 passed: PDF URL found")


# Test 2: Aucun PDF disponible
fake_response_data_no_pdf = {
    "title": "Closed access article",
    "openAccessPdf": None,
    "externalIds": {
        "DOI": "10.1234/closed"
    }
}

with patch(
    "urllib.request.urlopen",
    return_value=FakeResponse(fake_response_data_no_pdf)
):
    result = service.find_pdf("10.1234/closed")

assert result is None
print("Test 2 passed: No PDF found")


# Test 3: Erreur HTTP 429
http_error = HTTPError(
    url="https://api.semanticscholar.org",
    code=429,
    msg="Too Many Requests",
    hdrs=None,
    fp=BytesIO(b"Rate limit")
)

with patch(
    "urllib.request.urlopen",
    side_effect=http_error
):
    result = service.find_pdf("10.1234/test")

assert result is None
print("Test 3 passed: HTTP 429 handled")


print("\nAll SemanticScholarService tests passed!")
