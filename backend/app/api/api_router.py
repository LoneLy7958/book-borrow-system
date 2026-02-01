from fastapi import APIRouter
from app.api.routes import user_route, book_route, borrow_route

api_router = APIRouter()

api_router.include_router(user_route.router)
api_router.include_router(book_route.router)
api_router.include_router(borrow_route.router)
