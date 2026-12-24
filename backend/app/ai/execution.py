import asyncio
import time
from typing import Literal
from app.ai.contracts import ModelProvider, OutputT
from app.ai.errors import normalize_provider_error
from app.repositories.ai_model_call_repository import (
    complete_model_call,
    fail_model_call,
    start_model_call,
)
from app.schemas.ai import AIErrorResponse, ModelCallMetadata
from app.core.config import settings

async def execute_model_attempt(
    *,
    provider: ModelProvider,
    provider_name: Literal["groq", "openai"],
    user_id: int | None,
    run_id: str,
    prompt_version: str,
    attempt_number: int,
    system_prompt: str,
    user_prompt: str,
    output_schema: type[OutputT],
    timeout_seconds: float | None = None,
) -> tuple[OutputT, ModelCallMetadata] | AIErrorResponse:
    if attempt_number < 1:
        raise ValueError("attempt_number must start at 1")

    timeout = (
        settings.AI_MODEL_TIMEOUT_SECONDS
        if timeout_seconds is None
        else timeout_seconds
    )

    if timeout <=0:
        raise ValueError("timeout must be greater than 0")

    call_id = await asyncio.to_thread(
        start_model_call,
        run_id=run_id,
        user_id=user_id,
        provider=provider_name,
        model=provider.model_name,
        prompt_version=prompt_version,
        attempt_number=attempt_number,
    )

    started = time.perf_counter()

    try:
        async with asyncio.timeout(timeout):
            result, metadata = await provider.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                output_schema=output_schema,
                run_id=run_id,
                prompt_version=prompt_version,
            )
    except Exception as exception:
        error = normalize_provider_error(
            exception,
            run_id=run_id,
            provider=provider_name,
        )

        await asyncio.to_thread(
            fail_model_call,
            call_id=call_id,
            error=error,
            latency_ms=(time.perf_counter() - started) * 1000,
        )

        return error

    metadata.retry_count = attempt_number - 1

    await asyncio.to_thread(
        complete_model_call,
        call_id=call_id,
        metadata=metadata,
    )

    return result, metadata