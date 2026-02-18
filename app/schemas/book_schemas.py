from pydantic import BaseModel, Field
from enum import Enum

class BookGenre(str, Enum):
    FANTASY = "fantasy"
    HORROR = "horror"
    SCI_FI = "sci-fi"
    ROMANCE = "romance"


class Book(BaseModel):
    title: str
    author: str
    release: int = Field(gt=0, lt=2026)
    genre: BookGenre

class BookCreate(Book):
    pass

class BookResponse(Book):
    id: int

