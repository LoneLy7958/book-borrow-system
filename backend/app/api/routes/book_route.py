from fastapi import APIRouter, HTTPException
from app.schemas.book_schema import BookCreate
from app.services import book_service

router = APIRouter(prefix="/books", tags=["Books"])

@router.post("")
def create_book(book: BookCreate):
    return book_service.create_book(book.dict())

@router.get("")
def get_books():
    return book_service.get_books()
