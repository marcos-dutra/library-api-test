from fastapi import APIRouter
from schemas.book_schemas import BookCreate, BookResponse

router = APIRouter()

@router.post("/books")
def postBook(BookCreate):
    pass

@router.put("/books")
def putBook(BookCreate):
    pass

@router.delete("/books")
def deleteBook():
    pass

@router.get("/books")
def listBooks():
    pass

@router.get("/books")
def getBook():
    pass