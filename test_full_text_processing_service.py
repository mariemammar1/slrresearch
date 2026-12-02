from slrresearch.services.search.full_text_processing_service import (
    FullTextProcessingService
)


service = FullTextProcessingService(
    chunk_size=100,
    overlap=20
)


# Test 1: Clean text
dirty_text = "  Agentic AI   in Education \n\n enables agents. "

cleaned = service.clean_text(dirty_text)

assert cleaned == "Agentic AI in Education enables agents."

print("Test 1 passed: text cleaned")


# Test 2: Chunking
extraction_result = {
    "success": True,
    "pages": [
        {
            "page_number": 1,
            "text": "A" * 250
        },
        {
            "page_number": 2,
            "text": "B" * 50
        }
    ],
    "error": None
}

result = service.process_pages(extraction_result)

print("Test 2 result:")
print(result)

assert result["success"] is True
assert result["chunk_count"] == 4

assert result["chunks"][0]["page_number"] == 1
assert result["chunks"][1]["page_number"] == 1
assert result["chunks"][2]["page_number"] == 1
assert result["chunks"][3]["page_number"] == 2

assert len(result["chunks"][0]["text"]) == 100
assert len(result["chunks"][1]["text"]) == 100
assert len(result["chunks"][2]["text"]) == 90

print("Test 2 passed: chunking with overlap and page tracking")


# Test 3: Failed extraction
failed_result = {
    "success": False,
    "pages": [],
    "error": "PDF extraction failed"
}

result = service.process_pages(failed_result)

assert result["success"] is False
assert result["chunks"] == []
assert result["error"] == "PDF extraction failed"

print("Test 3 passed: failed extraction handled")


# Test 4: Empty page
empty_result = {
    "success": True,
    "pages": [
        {
            "page_number": 1,
            "text": "   "
        }
    ],
    "error": None
}

result = service.process_pages(empty_result)

assert result["chunk_count"] == 0

print("Test 4 passed: empty page ignored")


print("\nAll FullTextProcessingService tests passed!")