from fastapi import HTTPException

def bad_request(message: str, detail=None) -> None:
    raise HTTPException(status_code=400, detail={"error": message, "detail": detail})

def internal_error(message: str, detail=None) -> None:
    raise HTTPException(status_code=500, detail={"error": message, "detail": detail})

def gateway_timeout(message: str, detail=None) -> None:
    raise HTTPException(status_code=504, detail={"error": message, "detail": detail})
