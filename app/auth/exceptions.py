# exceptions.py
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.exceptions import HTTPException as StarletteHTTPException

class ExceptionHandlerMiddleware(BaseHTTPMiddleware):
    """
    Middleware لإعادة رسائل خطأ JSON موحدة لكل الأخطاء في المشروع.
    يشمل:
    - HTTPException من Starlette/FastAPI
    - RequestValidationError (خطأ في التحقق من البيانات)
    - أي خطأ غير متوقع (Internal server error)
    """
    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
            return response
        except StarletteHTTPException as exc:
            return JSONResponse(
                status_code=exc.status_code,
                content={"error": exc.detail, "status_code": exc.status_code}
            )
        except RequestValidationError as exc:
            return JSONResponse(
                status_code=422,
                content={"error": "Validation error", "details": exc.errors()}
            )
        except Exception as exc:
            # أي خطأ غير متوقع
            return JSONResponse(
                status_code=500,
                content={"error": "Internal server error", "details": str(exc)}
            )
