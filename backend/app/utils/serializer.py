def serialize_mongo(doc: dict) -> dict:
    doc["id"] = str(doc["_id"])
    del doc["_id"]

    # กรณีมี foreign key เป็น string อยู่แล้ว (ไม่ต้องแปลง)
    if "user_id" in doc:
        doc["user_id"] = str(doc["user_id"])
    if "book_id" in doc:
        doc["book_id"] = str(doc["book_id"])

    return doc
