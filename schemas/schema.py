from pydantic import BaseModel, Field, ConfigDict

class BookBase(BaseModel):
    title: str = Field(min_length=2, max_length=100)
    author: str = Field(min_length=2, max_length=30)
    year: int | None = Field(default=None, gt=0)
    pages: int | None = Field(default=None, gt=0)
    is_read: bool = False

class BookCreate(BookBase):
    pass

class BookRead(BookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class BookPut(BookBase):
    pass

class BookPatch(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=100)
    author: str | None = Field(default=None, min_length=2, max_length=30)
    year: int | None = Field(default=None, gt=0)
    pages: int | None = Field(default=None, gt=0)
    is_read: bool | None = None