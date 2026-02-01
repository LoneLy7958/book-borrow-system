from fastapi import APIRouter, HTTPException
from app.schemas.user_schema import UserCreate
from app.services import user_service

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("")
def create_user(user: UserCreate):
    try:
        return user_service.create_user(user.dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{user_id}")
def get_user(user_id: str):
    try:
        return user_service.get_user(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
