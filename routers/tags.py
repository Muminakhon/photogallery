from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from photo_gallery_api.database import get_db
from models.tag import Tag
from schemas.tag import Tag, TagCreate

router = APIRouter(prefix="/tags", tags=["tags"])

@router.get("/", response_model=list[Tag])
def get_tags(db: Session = Depends(get_db)):
    return db.query(Tag).all()

@router.post("/", response_model=Tag)
def create_tag(tag: TagCreate, db: Session = Depends(get_db)):
    db_tag = Tag(name=tag.name, photo_id=tag.photo_id)
    db.add(db_tag)
    db.commit()
    db.refresh(db_tag)
    return db_tag
