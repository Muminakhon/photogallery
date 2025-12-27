from pydantic import BaseModel

class AlbumBase(BaseModel):
    title: str
    description: str | None = None

class AlbumCreate(AlbumBase):
    pass

class Album(AlbumBase):
    id: int

    class Config:
        orm_mode = True
