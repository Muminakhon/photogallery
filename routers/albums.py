from fastapi import APIRouter
from models.album import Album

router = APIRouter()

@router.get("/test")
def test():
    return {"message": "Album router works"}


