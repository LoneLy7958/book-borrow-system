from datetime import datetime

def user_model(user: dict) -> dict:
    return {
        "name": user.get("name"),
        "email": user.get("email"),
        "role": user.get("role", "member"),
        "created_at": datetime.utcnow()
    }
