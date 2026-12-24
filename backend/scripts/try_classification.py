import asyncio
from uuid import uuid4

from app.ai.prompts.classification import (
    CLASSIFICATION_PROMPT_VERSION,
    CLASSIFICATION_SYSTEM_PROMPT,
)
from app.ai.router import get_groq_models, run_groq_workflow
from app.schemas.ai import (
    AIErrorResponse,
    ClassificationInput,
    ClassificationOutput,
)


async def main():
    task = ClassificationInput(
        title="Fix login failure affecting all users",
        description=(
            "All users receive an error when signing in. "
            "The application is currently inaccessible."
        ),
    )

    run_id = str(uuid4())

    print("Run ID:", run_id)
    print("Configured model order:", get_groq_models("classification"))

    response = await run_groq_workflow(
        workflow="classification",
        user_id=None,
        run_id=run_id,
        prompt_version=CLASSIFICATION_PROMPT_VERSION,
        system_prompt=CLASSIFICATION_SYSTEM_PROMPT,
        user_prompt=task.model_dump_json(),
        output_schema=ClassificationOutput,
    )

    if isinstance(response, AIErrorResponse):
        print("Workflow failed:")
        print(response.model_dump_json(indent=2))
        return

    result, metadata = response

    print("Classification:")
    print(result.model_dump_json(indent=2))

    print("Execution metadata:")
    print(metadata.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())