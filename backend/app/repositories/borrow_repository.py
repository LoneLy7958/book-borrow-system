from app.core.database import get_db
from bson import ObjectId

db = get_db()
collection = db["borrows"]

def create_borrow(data: dict) -> dict:
    result = collection.insert_one(data)
    data["_id"] = result.inserted_id
    return data


def get_borrow_by_id(borrow_id: str):
    return collection.find_one({"_id": ObjectId(borrow_id)})


def get_borrow_by_user(user_id: str):
    return list(collection.find({"user_id": user_id}))


def update_borrow_return(borrow_id: str, return_date, status: str):
    return collection.update_one(
        {"_id": ObjectId(borrow_id)},
        {"$set": {
            "return_date": return_date,
            "status": status
        }}
    )
