from langchain_openai import ChatOpenAI
from app.core.config import settings
import time

from pydantic import ValidationError

from app.ai.contracts import OutputT
from app.ai.errors import OutputValidationError
from app.schemas.ai import ModelCallMetadata

class OpenAIProvider:
    def __init__(self,model:str):
        if not settings.OPENAI_API_ENABLED:
            raise ValueError("OpenAI usage is disabled")
        if not settings.OPENAI_API_KEY.strip():
            raise ValueError("Open_AI_KEY is not configured")
        if not model.strip():
            raise ValueError("An OpenAI model ID is required")

        self.model_name = model

        self.client = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model=model,
            timeout=settings.AI_MODEL_TIMEOUT_SECONDS,
            max_tokens=settings.AI_MAX_OUTPUT_TOKENS,
            max_retries=0,
            use_responses_api=True,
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
            method="json_schema",
            strict=True,
            include_raw=True,
        )

        response = await structured_client.ainvoke([
            ("system", system_prompt),
            ("human", user_prompt),
        ])

        if response["parsing_error"] is not None:
            raise OutputValidationError(
                "OpenAI output failed schema validation"
            )

        if response["parsed"] is None:
            raise OutputValidationError(
                "OpenAI returned no structured output"
            )

        try:
            result = output_schema.model_validate(response["parsed"])
        except ValidationError:
            raise OutputValidationError(
                "OpenAI output failed schema validation"
            ) from None

        usage = response["raw"].usage_metadata or {}

        metadata = ModelCallMetadata(
            run_id=run_id,
            provider="openai",
            model=self.model_name,
            prompt_version=prompt_version,
            latency_ms=(time.perf_counter() - started) * 1000,
            input_tokens=usage.get("input_tokens"),
            output_tokens=usage.get("output_tokens"),
            retry_count=0,
            validation_status="passed",
        )

        return result, metadata