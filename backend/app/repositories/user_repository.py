from app.core.database import get_db
from bson import ObjectId

db = get_db()
collection = db["users"]

def create_user(user: dict) -> dict:
    result = collection.insert_one(user)
    user["_id"] = result.inserted_id
    return user


def get_user_by_id(user_id: str):
    return collection.find_one({"_id": ObjectId(user_id)})


def get_user_by_email(email: str):
    return collection.find_one({"email": email})
