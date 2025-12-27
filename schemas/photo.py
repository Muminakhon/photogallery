from pydantic import BaseModel

class PhotoBase(BaseModel):
    album_id: int
    description: str | None = None

class PhotoCreate(PhotoBase):
    filename: str

class Photo(PhotoBase):
    id: int
    filename: str

    class Config:
        orm_mode = True
