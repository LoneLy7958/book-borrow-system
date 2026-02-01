def book_model(data: dict):
    return {
        "title": data["title"],
        "author": data["author"],
        "total_quantity": data["total_quantity"],
        "available_quantity": data["total_quantity"]  # ✅ ถูก
    }
