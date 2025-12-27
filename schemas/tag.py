from pydantic import BaseModel

class TagBase(BaseModel):
    name: str
    photo_id: int

class TagCreate(TagBase):
    pass

class Tag(TagBase):
    id: int

    class Config:
        orm_mode = True
