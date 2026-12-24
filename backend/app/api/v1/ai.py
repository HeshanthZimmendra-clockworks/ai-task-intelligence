from typing import Literal

from fastapi import APIRouter, Depends, Path, Query
from fastapi.responses import JSONResponse

from app.core.dependencies import get_current_user
from app.models import User
from app.schemas.ai import AIErrorResponse, ClassificationResponse
from app.service.ai_service import classify_task


router = APIRouter(
    prefix="/ai",
    tags=["AI"],
)


ERROR_STATUS_CODES = {
    "provider_timeout": 504,
    "provider_rate_limit": 429,
    "provider_authentication_error": 503,
    "provider_unavailable": 503,
    "output_validation_failed": 502,
    "provider_disabled": 503,
    "invalid_input": 502,
    "internal_error": 500,
}


@router.post(
    "/tasks/{task_id}/classify",
    response_model=ClassificationResponse,
    responses={
        status: {"model": AIErrorResponse}
        for status in set(ERROR_STATUS_CODES.values())
            },
    )
async def classify_task_endpoint(
    task_id: int = Path(gt=0),
    provider_name: Literal["groq", "openai"] = Query(default="groq"),
    user: User = Depends(get_current_user),
):
    response = await classify_task(
        task_id=task_id,
        user_id=user.id,
        provider_name=provider_name,
    )

    if isinstance(response, AIErrorResponse):
        return JSONResponse(
            status_code=ERROR_STATUS_CODES[response.code],
            content=response.model_dump(mode="json"),
        )

    return response