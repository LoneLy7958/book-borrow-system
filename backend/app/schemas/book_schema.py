from pydantic import BaseModel
from typing import Optional

class BookCreate(BaseModel):
    title: str
    author: str
    category: Optional[str] = None
    total_quantity: int = 1


class BookResponse(BaseModel):
    id: str
    title: str
    author: str
    category: Optional[str]
    total_quantity: int
    available_quantity: int
