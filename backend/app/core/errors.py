import logging
from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

logger = logging.getLogger("app.errors")


def install_error_handlers(app: FastAPI):
    def response(status, code, message, details=None, headers=None):
        return JSONResponse(status_code=status,
            content={"error": {"code": code, "message": message, "details": details}}, headers=headers)

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        return response(exc.status_code, f"HTTP_{exc.status_code}", str(exc.detail), headers=exc.headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        errors = [{"loc": e["loc"], "msg": e["msg"], "type": e["type"]} for e in exc.errors()]
        return response(422, "VALIDATION_ERROR", "Request validation failed", jsonable_encoder(errors))

    @app.exception_handler(IntegrityError)
    async def conflict(request: Request, exc: IntegrityError):
        return response(409, "CONFLICT", "The operation conflicts with existing records")

    @app.exception_handler(SQLAlchemyError)
    async def database_error(request: Request, exc: SQLAlchemyError):
        # Never log SQL parameters, connection strings, credentials, or request bodies.
        logger.error("Database operation failed", extra={"error_type": type(exc).__name__})
        return response(503, "DATABASE_UNAVAILABLE", "Database temporarily unavailable")

    @app.exception_handler(Exception)
    async def unexpected_error(request: Request, exc: Exception):
        logger.error("Unhandled application error", extra={"error_type": type(exc).__name__})
        return response(500, "INTERNAL_ERROR", "An unexpected error occurred")
