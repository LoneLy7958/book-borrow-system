from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BorrowCreate(BaseModel):
    user_id: str
    book_id: str


class BorrowResponse(BaseModel):
    id: str
    user_id: str
    book_id: str
    borrow_date: datetime
    due_date: datetime
    return_date: Optional[datetime]
    status: str
