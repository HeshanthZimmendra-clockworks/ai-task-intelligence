from app.db.database import SessionLocal
from app.models.ai_model_call import AIModelCall
from sqlalchemy import func, update
from app.schemas.ai import AIErrorResponse, ModelCallMetadata
from app.schemas.ai import ModelCallMetadata

def start_model_call(
    *,
    run_id: str,
    user_id: int | None,
    provider: str,
    model: str,
    prompt_version: str,
    attempt_number: int,
) -> str:
    with SessionLocal.begin() as db:
        call = AIModelCall(
            run_id=run_id,
            user_id=user_id,
            provider=provider,
            model=model,
            prompt_version=prompt_version,
            attempt_number=attempt_number,
            status="started",
        )

        db.add(call)
        db.flush()

        call_id = call.id

    return call_id

def complete_model_call(
    *,
    call_id: str,
    metadata: ModelCallMetadata,
) -> None:
    if metadata.validation_status != "passed":
        raise ValueError("Successful calls require validated output")

    with SessionLocal.begin() as db:
        statement = (
            update(AIModelCall)
            .where(
                AIModelCall.id == call_id,
                AIModelCall.status == "started",
            )
            .values(
                status="succeeded",
                finished_at=func.now(),
                latency_ms=metadata.latency_ms,
                input_tokens=metadata.input_tokens,
                output_tokens=metadata.output_tokens,
                error_code=None,
            )
        )

        result = db.execute(statement)

        if result.rowcount != 1:
            raise ValueError(
                "Model-call record was not found or is already completed"
            )

def fail_model_call(
    *,
    call_id: str,
    error: AIErrorResponse,
    latency_ms: float,
) -> None:
    with SessionLocal.begin() as db:
        statement = (
            update(AIModelCall)
            .where(
                AIModelCall.id == call_id,
                AIModelCall.run_id == error.run_id,
                AIModelCall.status == "started",
            )
            .values(
                status="failed",
                finished_at=func.now(),
                latency_ms=latency_ms,
                error_code=error.code,
            )
        )

        result = db.execute(statement)

        if result.rowcount != 1:
            raise ValueError(
                "Model-call record was not found or is already completed"
            )