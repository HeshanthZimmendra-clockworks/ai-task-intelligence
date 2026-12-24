from typing import Literal

from app.core.config import settings
import asyncio
import time

from app.ai.contracts import OutputT
from app.ai.execution import execute_model_attempt
from app.ai.providers.groq import GroqProvider
from app.schemas.ai import AIErrorResponse, ModelCallMetadata
from app.ai.providers.openai import OpenAIProvider

_model_slots = asyncio.BoundedSemaphore(
    settings.AI_MAX_CONCURRENT_CALLS
)

Workflow = Literal[
    "classification",
    "planning",
    "blocker_analysis",
]


def get_groq_models(workflow: Workflow) -> list[str]:
    workflow_models = {
        "classification": settings.GROQ_CLASSIFICATION_MODELS,
        "planning": settings.GROQ_PLANNING_MODELS,
        "blocker_analysis": settings.GROQ_BLOCKER_ANALYSIS_MODELS,
    }

    if workflow not in workflow_models:
        raise ValueError(f"Unsupported workflow: {workflow}")

    configured = (
        workflow_models[workflow]
        or settings.GROQ_DEFAULT_MODELS
    )

    models = list(dict.fromkeys(
        model.strip()
        for model in configured
        if model.strip()
    ))

    if not models:
        raise ValueError(
            f"No Groq models configured for {workflow}"
        )

    return models

async def run_workflow(
    *,
    workflow: Workflow,
    provider_name: Literal["groq", "openai"] = "groq",
    user_id: int | None,
    run_id: str,
    prompt_version: str,
    system_prompt: str,
    user_prompt: str,
    output_schema: type[OutputT],
) -> tuple[OutputT, ModelCallMetadata] | AIErrorResponse:
    if provider_name == "groq":
        models = get_groq_models(workflow)
        provider_class = GroqProvider

    elif provider_name == "openai":
        if not settings.AI_OPENAI_ENABLED:
            return AIErrorResponse(
                run_id=run_id,
                code="provider_disabled",
                message="OpenAI usage is disabled.",
                retryable=False,
            )

        models = get_openai_models()
        provider_class = OpenAIProvider

    else:
        raise ValueError(f"Unsupported provider: {provider_name}")

    models = models[:settings.AI_MAX_MODEL_ATTEMPTS]
    deadline = time.monotonic() + settings.AI_TIMEOUT_SECONDS

    for attempt_number, model in enumerate(models, start=1):
        remaining = deadline - time.monotonic()

        if remaining <= 0:
            return AIErrorResponse(
                run_id=run_id,
                code="provider_timeout",
                message="The model execution time budget was exhausted.",
                retryable=True,
            )

        try:
            await asyncio.wait_for(
                _model_slots.acquire(),
                timeout=remaining,
            )
        except TimeoutError:
            return AIErrorResponse(
                run_id=run_id,
                code="provider_timeout",
                message="The request timed out waiting for execution capacity.",
                retryable=True,
            )

        try:
            remaining = deadline - time.monotonic()

            if remaining <= 0:
                return AIErrorResponse(
                    run_id=run_id,
                    code="provider_timeout",
                    message="The model execution time budget was exhausted.",
                    retryable=True,
                )

            response = await execute_model_attempt(
                provider=provider_class(model=model),
                provider_name=provider_name,
                user_id=user_id,
                run_id=run_id,
                prompt_version=prompt_version,
                attempt_number=attempt_number,
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                output_schema=output_schema,
                timeout_seconds=min(
                    remaining,
                    settings.AI_MODEL_TIMEOUT_SECONDS,
                ),
            )
        finally:
            _model_slots.release()

        if not isinstance(response, AIErrorResponse):
            return response

        if not response.retryable:
            return response

        if attempt_number == len(models):
            return response

        if response.code == "provider_rate_limit":
            delay = response.retry_after_seconds

            if delay is None:
                return response

            remaining = deadline - time.monotonic()

            if delay >= remaining:
                return response

            await asyncio.sleep(delay)

    raise RuntimeError("No model attempt was executed")

def get_openai_models() -> list[str]:
    if not settings.AI_OPENAI_ENABLED:
        raise ValueError("OpenAI usage is disabled")

    models = list(dict.fromkeys(
        model.strip()
        for model in settings.OPENAI_MODELS
        if model.strip()
    ))

    if not models:
        raise ValueError("No OpenAI models configured")

    return models

