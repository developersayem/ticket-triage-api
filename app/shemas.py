from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator


CategoryType = Literal["billing", "bug", "feature_request", "account", "other"]
PriorityType = Literal["P1", "P2", "P3", "P4"]
SentimentType = Literal["angry", "frustrated", "urgent", "neutral", "positive"]


class TriageRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    subject: str = Field(..., min_length=1, max_length=300)
    body: str = Field(..., min_length=1, max_length=15000)


class TriageResult(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    category: CategoryType
    priority: PriorityType
    sentiment: SentimentType
    one_line_summary: str = Field(..., min_length=3, max_length=240)
    suggested_team: str = Field(..., min_length=2, max_length=80)
    needs_human_review: bool = False

    @field_validator("one_line_summary")
    @classmethod
    def single_line_only(cls, value: str) -> str:
        cleaned = " ".join(value.split())
        if not cleaned:
            raise ValueError("one_line_summary cannot be empty")
        return cleaned

    @classmethod
    def fallback(cls, reason: str = "LLM output validation failed after retries") -> "TriageResult":
        return cls(
            category="other",
            priority="P2",
            sentiment="neutral",
            one_line_summary=reason[:240],
            suggested_team="support_leads",
            needs_human_review=True,
        )


class TriageResponse(BaseModel):
    ticket_id: int | None = None
    provider: str
    latency_ms: int
    result: TriageResult


class StatsResponse(BaseModel):
    total_tickets: int = 0
    human_review_count: int = 0
    by_category: dict[CategoryType, int] = Field(
        default_factory=lambda: {
            "billing": 0,
            "bug": 0,
            "feature_request": 0,
            "account": 0,
            "other": 0,
        }
    )
    by_priority: dict[PriorityType, int] = Field(
        default_factory=lambda: {
            "P1": 0,
            "P2": 0,
            "P3": 0,
            "P4": 0,
        }
    )