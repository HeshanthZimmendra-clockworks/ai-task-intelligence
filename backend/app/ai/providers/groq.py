from langchain_groq import ChatGroq

from app.core.config import settings

import time

from app.ai.contracts import OutputT
from app.schemas.ai import ModelCallMetadata
from pydantic import ValidationError

from app.ai.errors import OutputValidationError

class GroqProvider:
    def __init__(self, model: str):
        if not settings.GROQ_API_KEY.strip():
            raise ValueError("GROQ_API_KEY is not configured")

        if not model.strip():
            raise ValueError("A Groq model ID is required")

        self.model_name = model

        self.client = ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model=model,
            timeout=settings.AI_MODEL_TIMEOUT_SECONDS,
            max_tokens=settings.AI_MAX_OUTPUT_TOKENS,
            max_retries=0,
        )


    async def generate(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        output_schema: type[OutputT],
        run_id: str,
        prompt_version: str,
    ) -> tuple[OutputT, ModelCallMetadata]:
        started = time.perf_counter()

        structured_client = self.client.with_structured_output(
            output_schema,
            method="function_calling",
            include_raw=True,
        )

        response = await structured_client.ainvoke([
            ("system", system_prompt),
            ("human", user_prompt),
        ])

        if response["parsing_error"] is not None:
            raise OutputValidationError(
                "Groq output failed schema validation"
            )

        if response["parsed"] is None:
            raise OutputValidationError(
                "Groq returned no structured output"
            )

        try:
            result = output_schema.model_validate(response["parsed"])
        except ValidationError:
            raise OutputValidationError(
                "Groq output failed schema validation"
            ) from None

        usage = response["raw"].usage_metadata or {}

        metadata = ModelCallMetadata(
            run_id=run_id,
            provider="groq",
            model=self.model_name,
            prompt_version=prompt_version,
            latency_ms=(time.perf_counter() - started) * 1000,
            input_tokens=usage.get("input_tokens"),
            output_tokens=usage.get("output_tokens"),
            retry_count=0,
            validation_status="passed",
        )

        return result, metadata