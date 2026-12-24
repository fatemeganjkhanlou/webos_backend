from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.core.responses import fail


# تبدیل خطاها به شکل یکسان پاسخ
def register_error_handlers(app: FastAPI):
    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        return JSONResponse(fail("HTTP_ERROR", str(exc.detail)),
                            status_code=exc.status_code, headers=exc.headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        fields = ", ".join(".".join(map(str, e["loc"])) for e in exc.errors())
        return JSONResponse(fail("VALIDATION_ERROR", f"Invalid fields: {fields}"),
                            status_code=422)
