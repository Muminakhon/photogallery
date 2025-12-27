from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from photo_gallery_api.database import get_db
from models.photo import Photo as PhotoModel       # <-- SQLAlchemy-модель
from schemas.photo import Photo as PhotoSchema, PhotoCreate 

router = APIRouter(prefix="/photos", tags=["photos"])

@router.get("/", response_model=list[PhotoSchema])
def get_photos(db: Session = Depends(get_db)):
    return db.query(PhotoModel).all()

@router.post("/", response_model=PhotoSchema)
def create_photo(photo: PhotoCreate, db: Session = Depends(get_db)):
    db_photo = PhotoModel(
        album_id=photo.album_id,
        filename=photo.filename,
        description=photo.description
    )
    db.add(db_photo)
    db.commit()
    db.refresh(db_photo)
    return db_photo
