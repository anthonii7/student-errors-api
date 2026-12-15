from fastapi import Request
from fastapi.responses import JSONResponse


# ---------- custom exceptions ----------

class NotFoundError(Exception):
    """a resource doesn't exist (404)"""
    def __init__(self, detail: str):
        self.detail = detail
        super().__init__(detail)


class DuplicateError(Exception):
    """something unique is already taken (409)"""
    def __init__(self, detail: str):
        self.detail = detail
        super().__init__(detail)


class AppValidationError(Exception):
    """a business rule Pydantic can't check by itself (422)"""
    def __init__(self, detail: str):
        self.detail = detail
        super().__init__(detail)


# ---------- handlers ----------
# every error comes back in the same shape:
# {"error": "...", "message": "...", "status_code": ...}

def error_response(error: str, message: str, status_code: int) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={"error": error, "message": message, "status_code": status_code},
    )


async def not_found_handler(request: Request, exc: NotFoundError):
    return error_response("Not Found", exc.detail, 404)


async def duplicate_handler(request: Request, exc: DuplicateError):
    return error_response("Duplicate", exc.detail, 409)


async def app_validation_handler(request: Request, exc: AppValidationError):
    return error_response("Validation Error", exc.detail, 422)
