from pymongo import MongoClient
import os

MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("DB_NAME")

if not MONGO_URL or not DB_NAME:
    raise RuntimeError("Missing MONGO_URL or DB_NAME in environment variables")

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

def get_db():
    return db
