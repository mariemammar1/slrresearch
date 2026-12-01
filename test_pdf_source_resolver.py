from slrresearch.services.search.pdf_source_resolver import PDFSourceResolver


class FakeOpenAlex:

    def find_pdf_sources(self, doi):
        return [
            "https://example.com/openalex1.pdf",
            "https://example.com/shared.pdf"
        ]


class FakeSemanticScholar:

    def find_pdf(self, doi):
        return "https://example.com/shared.pdf"


class FakeCrossref:

    def find_pdf_sources(self, doi):
        return [
            "https://example.com/crossref1.pdf",
            "https://example.com/openalex1.pdf"
        ]


def test_combining_sources():

    resolver = PDFSourceResolver(
        openalex_service=FakeOpenAlex(),
        semantic_scholar_service=FakeSemanticScholar(),
        crossref_service=FakeCrossref()
    )

    result = resolver.find_pdf_sources("10.1234/test")

    print("Test 1 result:", result)

    expected = [
        "https://example.com/openalex1.pdf",
        "https://example.com/shared.pdf",
        "https://example.com/crossref1.pdf"
    ]

    assert result == expected

    print("Test 1 passed: three sources combined and duplicates removed")


def test_openalex_failure():

    class BrokenOpenAlex:

        def find_pdf_sources(self, doi):
            raise Exception("OpenAlex unavailable")

    resolver = PDFSourceResolver(
        openalex_service=BrokenOpenAlex(),
        semantic_scholar_service=FakeSemanticScholar(),
        crossref_service=FakeCrossref()
    )

    result = resolver.find_pdf_sources("10.1234/test")

    assert "https://example.com/shared.pdf" in result
    assert "https://example.com/crossref1.pdf" in result

    print("Test 2 passed: other services work after OpenAlex failure")


def test_semantic_scholar_failure():

    class BrokenSemanticScholar:

        def find_pdf(self, doi):
            raise Exception("Semantic Scholar unavailable")

    resolver = PDFSourceResolver(
        openalex_service=FakeOpenAlex(),
        semantic_scholar_service=BrokenSemanticScholar(),
        crossref_service=FakeCrossref()
    )

    result = resolver.find_pdf_sources("10.1234/test")

    assert "https://example.com/openalex1.pdf" in result
    assert "https://example.com/crossref1.pdf" in result

    print("Test 3 passed: other services work after Semantic Scholar failure")


def test_crossref_failure():

    class BrokenCrossref:

        def find_pdf_sources(self, doi):
            raise Exception("Crossref unavailable")

    resolver = PDFSourceResolver(
        openalex_service=FakeOpenAlex(),
        semantic_scholar_service=FakeSemanticScholar(),
        crossref_service=BrokenCrossref()
    )

    result = resolver.find_pdf_sources("10.1234/test")

    assert "https://example.com/openalex1.pdf" in result
    assert "https://example.com/shared.pdf" in result

    print("Test 4 passed: other services work after Crossref failure")


def test_all_sources_empty():

    class EmptyOpenAlex:

        def find_pdf_sources(self, doi):
            return []

    class EmptySemanticScholar:

        def find_pdf(self, doi):
            return None

    class EmptyCrossref:

        def find_pdf_sources(self, doi):
            return []

    resolver = PDFSourceResolver(
        openalex_service=EmptyOpenAlex(),
        semantic_scholar_service=EmptySemanticScholar(),
        crossref_service=EmptyCrossref()
    )

    result = resolver.find_pdf_sources("10.1234/test")

    assert result == []

    print("Test 5 passed: empty results handled")


def test_empty_doi():

    resolver = PDFSourceResolver(
        openalex_service=FakeOpenAlex(),
        semantic_scholar_service=FakeSemanticScholar(),
        crossref_service=FakeCrossref()
    )

    result = resolver.find_pdf_sources("")

    assert result == []

    print("Test 6 passed: empty DOI handled")


if __name__ == "__main__":

    test_combining_sources()
    test_openalex_failure()
    test_semantic_scholar_failure()
    test_crossref_failure()
    test_all_sources_empty()
    test_empty_doi()

    print("\nAll PDFSourceResolver tests passed!")