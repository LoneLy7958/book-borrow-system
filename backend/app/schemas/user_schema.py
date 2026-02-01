from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# ใช้ตอนรับข้อมูล (POST)
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    role: Optional[str] = "member"


# ใช้ตอนส่งข้อมูลกลับ (Response)
class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str
    created_at: datetime
