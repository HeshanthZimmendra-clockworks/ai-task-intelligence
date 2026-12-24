import asyncio
from types import SimpleNamespace

from app.ai import router
from app.schemas.ai import (
    AIErrorResponse,
    ClassificationOutput,
    ModelCallMetadata,
)


def test_timeout_falls_back_and_stops_after_success(monkeypatch):
    attempts = []

    monkeypatch.setattr(
        router,
        "get_groq_models",
        lambda workflow: ["model-one", "model-two", "model-three"],
    )

    monkeypatch.setattr(
        router,
        "GroqProvider",
        lambda model: SimpleNamespace(model_name=model),
    )

    monkeypatch.setattr(router.settings, "AI_MAX_MODEL_ATTEMPTS", 3)
    monkeypatch.setattr(router.settings, "AI_TIMEOUT_SECONDS", 60)
    monkeypatch.setattr(router.settings, "AI_MODEL_TIMEOUT_SECONDS", 20)

    async def fake_attempt(**kwargs):
        model = kwargs["provider"].model_name
        attempts.append((model, kwargs["attempt_number"]))

        if model == "model-one":
            return AIErrorResponse(
                run_id=kwargs["run_id"],
                code="provider_timeout",
                message="Simulated timeout.",
                retryable=True,
            )

        return (
            ClassificationOutput(
                category="bug",
                suggested_priority="high",
                explanation="All users are unable to sign in.",
                clarification_required=False,
                clarification_questions=[],
            ),
            ModelCallMetadata(
                run_id=kwargs["run_id"],
                provider="groq",
                model=model,
                prompt_version=kwargs["prompt_version"],
                latency_ms=10,
                input_tokens=None,
                output_tokens=None,
                retry_count=kwargs["attempt_number"] - 1,
                validation_status="passed",
            ),
        )

    monkeypatch.setattr(router, "execute_groq_attempt", fake_attempt)

    response = asyncio.run(
        router.run_groq_workflow(
            workflow="classification",
            user_id=None,
            run_id="fallback-test",
            prompt_version="classification-v1",
            system_prompt="Test instructions",
            user_prompt="Test task",
            output_schema=ClassificationOutput,
        )
    )

    assert not isinstance(response, AIErrorResponse)

    result, metadata = response

    assert result.category == "bug"
    assert metadata.model == "model-two"
    assert attempts == [
        ("model-one", 1),
        ("model-two", 2),
    ]