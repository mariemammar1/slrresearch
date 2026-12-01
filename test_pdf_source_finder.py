from unittest.mock import patch

from slrresearch.services.search.pdf_source_finder import PDFSourceFinder


class FakeResponse:

    def __init__(self, data):
        self.data = data

    def read(self):
        return self.data

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        return False


finder = PDFSourceFinder()


# Test 1: Multiple PDF sources + duplicate
mock_data = {
    "best_oa_location": {
        "pdf_url": "https://repository.org/best.pdf"
    },
    "locations": [
        {"pdf_url": "https://repository.org/best.pdf"},
        {"pdf_url": "https://archive.org/second.pdf"},
        {"pdf_url": None}
    ]
}

with patch(
    "urllib.request.urlopen",
    return_value=FakeResponse(
        __import__("json").dumps(mock_data).encode("utf-8")
    )
):
    urls = finder.find_pdf_sources("10.1234/example")

print("Test 1: Multiple sources")
print(urls)

assert urls == [
    "https://repository.org/best.pdf",
    "https://archive.org/second.pdf"
]


# Test 2: DOI URL format
with patch(
    "urllib.request.urlopen",
    return_value=FakeResponse(
        __import__("json").dumps(mock_data).encode("utf-8")
    )
) as mock_urlopen:

    urls2 = finder.find_pdf_sources(
        "https://doi.org/10.1234/example"
    )

print("\nTest 2: DOI URL normalization")
print(urls2)

assert urls2 == urls
request = mock_urlopen.call_args[0][0]
assert "doi:10.1234/example" in request.full_url


# Test 3: No PDF sources
empty_data = {
    "best_oa_location": None,
    "locations": []
}

with patch(
    "urllib.request.urlopen",
    return_value=FakeResponse(
        __import__("json").dumps(empty_data).encode("utf-8")
    )
):
    urls3 = finder.find_pdf_sources("10.1234/empty")

print("\nTest 3: No sources")
print(urls3)

assert urls3 == []


print("\nAll tests passed!")