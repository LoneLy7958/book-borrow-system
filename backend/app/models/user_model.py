from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)


def user_model(data: dict):
    return {
        "name": data["name"],
        "email": data["email"],
        "password": hash_password(data["password"]),
        "role": data.get("role", "user")
    }
