from fastapi import FastAPI
from app.api.api_router import api_router

app = FastAPI(title="Book Borrow System")

app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "Backend is running"}
