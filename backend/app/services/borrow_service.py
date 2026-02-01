from datetime import datetime
from bson import ObjectId
from bson.errors import InvalidId

from app.repositories import (
    borrow_repository,
    book_repository,
    user_repository
)
from app.models.borrow_model import borrow_model
from app.utils.serializer import serialize_mongo


def borrow_book(data: dict):
    # 0. ตรวจ ObjectId ของ user_id และ book_id
    try:
        ObjectId(data["user_id"])
        ObjectId(data["book_id"])
    except InvalidId:
        raise ValueError("Invalid user_id or book_id format")

    # 1. ตรวจ user
    user = user_repository.get_user_by_id(data["user_id"])
    if not user:
        raise ValueError("User not found")

    # 2. ตรวจ book
    book = book_repository.get_book_by_id(data["book_id"])
    if not book:
        raise ValueError("Book not found")

    # 3. ตรวจจำนวนหนังสือ
    if book["total_quantity"] <= 0 or book["available_quantity"] <= 0:
        raise ValueError("Book is not available")

    # 4. สร้าง borrow record
    borrow = borrow_model(data)
    created = borrow_repository.create_borrow(borrow)

    # 5. ลดจำนวนหนังสือ
    book_repository.update_book_quantity(
        data["book_id"],
        book["available_quantity"] - 1
    )

    return serialize_mongo(created)


def return_book(borrow_id: str):
    # ตรวจ ObjectId
    try:
        ObjectId(borrow_id)
    except InvalidId:
        raise ValueError("Invalid borrow_id format")

    borrow = borrow_repository.get_borrow_by_id(borrow_id)
    if not borrow:
        raise ValueError("Borrow record not found")

    if borrow["return_date"] is not None:
        raise ValueError("Book already returned")

    now = datetime.utcnow()
    status = "RETURNED" if now <= borrow["due_date"] else "LATE"

    borrow_repository.update_borrow_return(
        borrow_id,
        return_date=now,
        status=status
    )

    updated = borrow_repository.get_borrow_by_id(borrow_id)

    book = book_repository.get_book_by_id(updated["book_id"])
    book_repository.update_book_quantity(
        updated["book_id"],
        book["available_quantity"] + 1
    )

    return serialize_mongo(updated)
