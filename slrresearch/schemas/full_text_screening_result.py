from typing import Literal

from pydantic import BaseModel, Field


class Evidence(BaseModel):

    criterion: str = Field(
        description="The screening criterion supported by this evidence"
    )

    page_number: int = Field(
        ge=1,
        description="Page number where the evidence was found"
    )

    excerpt: str = Field(
        description="Exact excerpt from the article"
    )


class FullTextScreeningResult(BaseModel):

    article_title: str

    decision: Literal[
        "include",
        "exclude",
        "uncertain"
    ]

    justification: str

    matched_criteria: list[str] = Field(
        default_factory=list
    )

    exclusion_reasons: list[str] = Field(
        default_factory=list
    )

    evidence: list[Evidence] = Field(
        default_factory=list
    )

    requires_human_validation: bool = True