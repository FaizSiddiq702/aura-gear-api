"""Turn every error into the same JSON shape as a normal response."""

from http import HTTPStatus

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from starlette.exceptions import HTTPException

from app.schemas.shared import api_error


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(HTTPException)
    async def http_error(_: Request, exc: HTTPException) -> JSONResponse:
        code = HTTPStatus(exc.status_code).name
        return JSONResponse(api_error(code, str(exc.detail)), exc.status_code, headers=exc.headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error(_: Request, exc: RequestValidationError) -> JSONResponse:
        # Leave out "input": it can hold a password.
        fields = [{"loc": e["loc"], "msg": e["msg"]} for e in exc.errors()]
        body = api_error("VALIDATION_ERROR", "Request is not valid", {"fields": fields})
        return JSONResponse(jsonable_encoder(body), 422)

    @app.exception_handler(IntegrityError)
    async def integrity_error(_: Request, exc: IntegrityError) -> JSONResponse:
        message = "A record with this value already exists, or a linked record is missing or still in use"
        return JSONResponse(api_error("CONFLICT", message), 409)
