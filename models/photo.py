from sqlalchemy import Column, Integer, String, ForeignKey
from photo_gallery_api.database import Base, get_db
from models.album import Album


class Photo(Base):
    __tablename__ = "photos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    file_path = Column(String, nullable=True)
    album_id = Column(Integer, ForeignKey("albums.id"), nullable=True)
