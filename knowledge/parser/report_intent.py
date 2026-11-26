from __future__ import annotations

from pydantic import BaseModel, Field


class ReportIntent(BaseModel):
    """Schema used to validate curated semantic retrieval examples."""

    domains: list[str] = Field(default_factory=list)
    metrics: list[str] = Field(default_factory=list)
    grain: str = ""
    dimensions: list[str] = Field(default_factory=list)
    time: dict = Field(default_factory=dict)
    filters: dict = Field(default_factory=dict)
    attributes: list[str] = Field(default_factory=list)
    document_state: str = ""
    requested_view: str = ""
    assumptions: list[str] = Field(default_factory=list)
    status: str = "ready"

