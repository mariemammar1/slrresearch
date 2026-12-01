from slrresearch.schemas.download_result import DownloadResult


# Test 1: successful download
result = DownloadResult(
    title="Agentic AI in Education",
    doi="10.1234/example",
    article_url="https://example.com/article",
    status="downloaded",
    pdf_path="data/raw/pdfs/article.pdf",
    source_url="https://example.com/article.pdf",
)

print("Test 1: Valid result")
print(result.model_dump())


# Test 2: unavailable PDF
result2 = DownloadResult(
    title="Another article",
    status="unavailable",
)

print("\nTest 2: Unavailable result")
print(result2.model_dump())


# Test 3: invalid status
try:
    DownloadResult(
        title="Invalid article",
        status="pending",
    )
except Exception as e:
    print("\nTest 3: Invalid status rejected")
    print(type(e).__name__)