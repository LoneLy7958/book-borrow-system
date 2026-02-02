from datetime import datetime, timedelta
from jose import jwt
from app.repositories import user_repository
from app.models.user_model import verify_password

SECRET_KEY = "SECRET_KEY_CHANGE_LATER"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def register(data: dict):
    if user_repository.get_user_by_email(data["email"]):
        raise ValueError("Email already exists")

    user = user_repository.create_user(data)
    user["id"] = str(user["_id"])
    del user["_id"]
    del user["password"]
    return user


def login(email: str, password: str):
    user = user_repository.get_user_by_email(email)
    if not user:
        raise ValueError("Invalid credentials")

    if not verify_password(password, user["password"]):
        raise ValueError("Invalid credentials")

    token = create_access_token({
        "user_id": str(user["_id"]),
        "role": user["role"]
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }
