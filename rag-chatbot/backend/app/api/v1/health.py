from fastapi import APIRouter

router = APIRouter()

@router.get("/health", tags=["health"])
def get_health_status():
    """
    Health check endpoint to ensure the API is running.
    """
    return {"status": "ok"}