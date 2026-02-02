from fastapi import APIRouter, HTTPException
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(data: dict):
    try:
        return auth_service.register(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login")
def login(data: dict):
    try:
        return auth_service.login(data["email"], data["password"])
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
