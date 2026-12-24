from pydantic import BaseModel, ConfigDict, Field
from typing import Literal


class ClassificationOutput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    category: Literal[
        "feature", "bug", "maintenance", "documentation", "other"
    ]
    suggested_priority: Literal["low", "medium", "high"] | None
    explanation: str = Field(min_length=1, max_length=1_000)
    clarification_required: bool
    clarification_questions: list[str] = Field(max_length=3)

class PlanningInput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    title:str = Field(min_length=1, max_length=150)
    description: str = Field(default="", max_length=20_000)
    constraints: list[str] = Field(default_factory=list, max_length=10)

class PlanStep(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    title: str = Field(min_length=1, max_length=150)
    details: str = Field(min_length=1, max_length=1_000)

class PlanningOutput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    summary: str = Field(min_length=1, max_length=1_000)
    steps: list[PlanStep] = Field(min_length=1, max_length=10)
    risks: list[str] = Field(max_length=5)
    clarification_required: bool
    clarification_questions: list[str] = Field(max_length=3)

class BlockerAnalysisInput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    title: str = Field(min_length=1, max_length=150)
    description: str = Field(default="", max_length=20_000)
    reported_blocker: str = Field(min_length=1, max_length=5_000)

class BlockerHypothesis(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    possible_cause: str = Field(min_length=1, max_length=500)
    verification_step:str = Field(min_length=1, max_length=1000)

class BlockerAnalysisOutput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    observed_facts: list[str] = Field(min_length=1, max_length=10)
    hypotheses: list[BlockerHypothesis] = Field(max_length=5)
    suggested_next_actions: list[str] = Field(max_length=5)
    clarification_required: bool
    clarification_questions: list[str] = Field(max_length=3)

class ModelCallMetadata(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    run_id: str = Field(min_length=1, max_length=100)
    provider: Literal["groq", "openai"]
    model: str = Field(min_length=1, max_length=150)
    prompt_version: str = Field(min_length=1, max_length=100)

    latency_ms: float = Field(ge=0)
    input_tokens: int | None = Field(ge=0)
    output_tokens: int | None = Field(ge=0)
    retry_count: int = Field(ge=0)

    validation_status: Literal["passed", "failed", "not_run"]

class AIErrorResponse(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    run_id: str = Field(min_length=1, max_length=100)

    code: Literal[
        "invalid_input",
        "provider_timeout",
        "provider_rate_limit",
        "provider_authentication_error",
        "provider_unavailable",
        "output_validation_failed",
        "provider_disabled",
        "internal_error",
    ]

    message: str = Field(min_length=1, max_length=500)
    retryable: bool
    retry_after_seconds: float | None = Field(
        default=None,
        ge=0,
        allow_inf_nan=False,
    )

class ClassificationInput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    title: str = Field(min_length=1, max_length=150)
    description: str = Field(default="", max_length=20_000)

class ClassificationResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    result: ClassificationOutput
    metadata: ModelCallMetadata