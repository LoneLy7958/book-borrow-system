from app.repositories import user_repository
from app.models.user_model import user_model
from app.utils.serializer import serialize_mongo

def create_user(data: dict):
    # เช็ก email ซ้ำ
    existing = user_repository.get_user_by_email(data["email"])
    if existing:
        raise ValueError("Email already exists")

    user = user_model(data)
    created = user_repository.create_user(user)
    return serialize_mongo(created)

def get_user(user_id: str):
    user = user_repository.get_user_by_id(user_id)
    if not user:
        raise ValueError("User not found")

    return serialize_mongo(user)