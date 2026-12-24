import groq
from typing import Literal

import groq
import openai

from app.schemas.ai import AIErrorResponse


class OutputValidationError(Exception):
    """The model response did not satisfy the output contract."""


def normalize_groq_error(
    error: Exception,
    *,
    run_id: str,
) -> AIErrorResponse:
    global retry_after_seconds
    if isinstance(error, OutputValidationError):
        code = "output_validation_failed"
        message = "The AI response did not match the required format."
        retryable = True


    elif isinstance(error, (groq.APITimeoutError, TimeoutError)):
        code = "provider_timeout"
        message = "Groq did not respond within the allowed time."
        retryable = True


    elif isinstance(error, groq.RateLimitError):

        code = "provider_rate_limit"

        message = "Groq's request or token limit was reached."

        retryable = True

        retry_after = error.response.headers.get("retry-after")

        if retry_after is not None:

            try:

                seconds = float(retry_after)

                if 0 <= seconds < float("inf"):

                    retry_after_seconds = seconds

            except ValueError:

                pass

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
        retry_after_seconds=retry_after_seconds,
    )

def normalize_provider_error(
    error: Exception,
    *,
    run_id: str,
    provider: Literal["groq", "openai"],
) -> AIErrorResponse:
    sdk = {
        "groq": groq,
        "openai": openai,
    }[provider]

    name = "Groq" if provider == "groq" else "OpenAI"
    retry_after_seconds = None

    if isinstance(error, OutputValidationError):
        code = "output_validation_failed"
        message = "The AI response did not match the required format."
        retryable = True

    elif isinstance(error, (sdk.APITimeoutError, TimeoutError)):
        code = "provider_timeout"
        message = f"{name} did not respond within the allowed time."
        retryable = True

    elif isinstance(error, sdk.RateLimitError):
        code = "provider_rate_limit"
        message = f"{name}'s request or token limit was reached."
        retryable = True

        retry_after = error.response.headers.get("retry-after")

        if retry_after is not None:
            try:
                seconds = float(retry_after)

                if 0 <= seconds < float("inf"):
                    retry_after_seconds = seconds
            except ValueError:
                pass

    elif isinstance(error, sdk.AuthenticationError):
        code = "provider_authentication_error"
        message = f"{name} authentication failed."
        retryable = False

    elif isinstance(error, sdk.BadRequestError):
        code = "invalid_input"
        message = f"{name} rejected the model request."
        retryable = False

    elif isinstance(error, sdk.APIConnectionError):
        code = "provider_unavailable"
        message = f"The application could not connect to {name}."
        retryable = True

    elif isinstance(error, sdk.APIStatusError):
        code = "provider_unavailable"
        message = f"{name} could not process the request."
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
        retry_after_seconds=retry_after_seconds,
    )


def normalize_groq_error(
    error: Exception,
    *,
    run_id: str,
) -> AIErrorResponse:
    return normalize_provider_error(
        error,
        run_id=run_id,
        provider="groq",
    )


def normalize_openai_error(
    error: Exception,
    *,
    run_id: str,
) -> AIErrorResponse:
    return normalize_provider_error(
        error,
        run_id=run_id,
        provider="openai",
    )