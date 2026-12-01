from typing import Literal

from pydantic import BaseModel, Field


class DownloadResult(BaseModel):
    title: str = Field(description="Title of the scientific article")
    doi: str | None = Field(default=None, description="Article DOI")
    article_url: str | None = Field(
        default=None,
        description="Original article URL"
    )

    status: Literal[
        "downloaded",
        "unavailable",
        "failed",
        "skipped"
    ] = Field(description="PDF acquisition status")

    pdf_path: str | None = Field(
        default=None,
        description="Local path to the downloaded PDF"
    )

    source_url: str | None = Field(
        default=None,
        description="URL from which the PDF was downloaded"
    )

    error_message: str | None = Field(
        default=None,
        description="Error details if the download failed"
    )