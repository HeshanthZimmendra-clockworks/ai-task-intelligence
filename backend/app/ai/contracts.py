from typing import Protocol, TypeVar

from pydantic import BaseModel

from app.ai.errors import OutputValidationError
from app.schemas.ai import ModelCallMetadata
import groq

from app.schemas.ai import AIErrorResponse

OutputT = TypeVar("OutputT", bound=BaseModel)


class ModelProvider(Protocol):

    model_name: str

    async def generate(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        output_schema: type[OutputT],
        run_id: str,
        prompt_version: str,
    ) -> tuple[OutputT, ModelCallMetadata]:
        ...

    def normalize_groq_error(
        error: Exception,
        *,
        run_id: str,
    ) -> AIErrorResponse:
        if isinstance(error, OutputValidationError):
            code = "output_validation_failed"
            message = "The AI response did not match the required format."
            retryable = True

        elif isinstance(error, groq.APITimeoutError):
            code = "provider_timeout"
            message = "Groq did not respond within the allowed time."
            retryable = True

        elif isinstance(error, groq.RateLimitError):
            code = "provider_rate_limit"
            message = "Groq's request or token limit was reached."
            retryable = True

        elif isinstance(error, groq.AuthenticationError):
            code = "provider_authentication_error"
            message = "Groq authentication failed."
            retryable = False

        elif isinstance(error, groq.BadRequestError):
            code = "invalid_input"
            message = "Groq rejected the model request."
            retryable = False

        elif isinstance(error, groq.APIConnectionError):
            code = "provider_unavailable"
            message = "The application could not connect to Groq."
            retryable = True

        elif isinstance(error, groq.APIStatusError):
            code = "provider_unavailable"
            message = "Groq could not process the request."
            retryable = error.status_code >= 500

        else:
            code = "internal_error"
            message = "An unexpected error occurred during model execution."
            retryable = False

        return AIErrorResponse(
            run_id=run_id,
            code=code,
            message=message,
            retryable=retryable,
        )