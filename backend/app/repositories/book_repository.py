from app.core.database import get_db
from bson import ObjectId

db = get_db()
collection = db["books"]

def create_book(book: dict) -> dict:
    result = collection.insert_one(book)
    book["_id"] = result.inserted_id
    return book


def get_book_by_id(book_id: str):
    return collection.find_one({"_id": ObjectId(book_id)})


def update_book_quantity(book_id: str, available_quantity: int):
    return collection.update_one(
        {"_id": ObjectId(book_id)},
        {"$set": {"available_quantity": available_quantity}}
    )


def get_all_books():
    return list(collection.find())
