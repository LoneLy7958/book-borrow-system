from fastapi import APIRouter, HTTPException
from app.schemas.borrow_schema import BorrowCreate
from app.services import borrow_service

router = APIRouter(prefix="/borrow", tags=["Borrow"])

@router.post("")
def borrow_book(data: BorrowCreate):
    try:
        return borrow_service.borrow_book(data.dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/return/{borrow_id}")
def return_book(borrow_id: str):
    try:
        return borrow_service.return_book(borrow_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
