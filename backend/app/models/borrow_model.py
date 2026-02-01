from datetime import datetime, timedelta

def borrow_model(data: dict) -> dict:
    return {
        "user_id": data.get("user_id"),   # FK (เชิงตรรกะ)
        "book_id": data.get("book_id"),   # FK (เชิงตรรกะ)
        "borrow_date": datetime.utcnow(),
        "due_date": datetime.utcnow() + timedelta(days=7),
        "return_date": None,
        "status": "BORROWED"
    }
