from fastapi.responses import JSONResponse

class JSONResponseMixin:
    def json_response_maker(status_code: int, error: str, message: str) -> JSONResponse:
        return JSONResponse(
            status_code = status_code,
                content = {
                "error": error,
                "message": message
            }
        )