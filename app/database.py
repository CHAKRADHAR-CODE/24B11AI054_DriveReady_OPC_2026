"""MongoDB connection and collection helpers."""
from functools import lru_cache
from pymongo import MongoClient
from pymongo.database import Database
from app.config import get_settings

@lru_cache
def get_client() -> MongoClient:
    settings = get_settings()
    return MongoClient(settings.mongodb_uri, serverSelectionTimeoutMS=5000)

def get_db() -> Database:
    settings = get_settings()
    return get_client()[settings.mongodb_database]

def ensure_indexes() -> None:
    db = get_db()
    db.categories.create_index("slug", unique=True)
    db.rental_items.create_index("item_id", unique=True)
    db.rental_items.create_index([("category_slug", 1), ("city", 1), ("active", 1)])
    db.bookings.create_index("booking_id", unique=True)
    db.bookings.create_index([("item_id", 1), ("pickup_at", 1), ("return_at", 1), ("status", 1)])
    db.customers.create_index("customer_id", unique=True)
