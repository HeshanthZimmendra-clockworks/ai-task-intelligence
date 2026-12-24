import asyncio
from typing import Literal
from uuid import uuid4

from app.ai.prompts.classification import (
    CLASSIFICATION_PROMPT_VERSION,
    CLASSIFICATION_SYSTEM_PROMPT,
)
from app.ai.router import run_workflow
from app.db.database import SessionLocal
from app.schemas.ai import (
    AIErrorResponse,
    ClassificationInput,
    ClassificationOutput,
    ClassificationResponse,
)
from app.service.task_service import task_service


def load_classification_input(
    *,
    task_id: int,
    user_id: int,
) -> ClassificationInput:
    with SessionLocal() as db:
        task = task_service.get_task_by_id(
            db,
            task_id,
            user_id,
        )

        return ClassificationInput(
            title=task.title,
            description=task.description or "",
        )


async def classify_task(
    *,
    task_id: int,
    user_id: int,
    provider_name: Literal["groq", "openai"] = "groq",
) -> ClassificationResponse | AIErrorResponse:
    task_input = await asyncio.to_thread(
        load_classification_input,
        task_id=task_id,
        user_id=user_id,
    )

    response = await run_workflow(
        workflow="classification",
        provider_name=provider_name,
        user_id=user_id,
        run_id=str(uuid4()),
        prompt_version=CLASSIFICATION_PROMPT_VERSION,
        system_prompt=CLASSIFICATION_SYSTEM_PROMPT,
        user_prompt=task_input.model_dump_json(),
        output_schema=ClassificationOutput,
    )

    if isinstance(response, AIErrorResponse):
        return response

    result, metadata = response

    return ClassificationResponse(
        result=result,
        metadata=metadata,
    )