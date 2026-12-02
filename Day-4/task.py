"""Day 4: MongoDB-backed multi-category rental catalogue and booking workflow.

Install pymongo and configure MONGODB_URI for your local or Atlas database.
Run from the repository root: python Day-4/task.py
"""
import os
from datetime import datetime, timezone
from uuid import uuid4
from pymongo import MongoClient
from pymongo.errors import PyMongoError

MONGO_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGODB_DATABASE", "rentverse")
CATEGORIES = [
    {"slug": "bikes", "name": "Bikes"},
    {"slug": "cars", "name": "Cars"},
    {"slug": "scooters", "name": "Scooters"},
    {"slug": "commercial_vehicles", "name": "Commercial Vehicles"},
    {"slug": "other", "name": "Other Rental Items"},
]
DEMO_ITEMS = [
    {"item_id": "RV-BIKE-001", "name": "Demo commuter bike", "category_slug": "bikes", "city": "Rajahmundry", "daily_rate_inr": 500, "quantity_total": 3, "active": True},
    {"item_id": "RV-CAR-001", "name": "Demo hatchback", "category_slug": "cars", "city": "Amalapuram", "daily_rate_inr": 1800, "quantity_total": 2, "active": True},
    {"item_id": "RV-SCOOTER-001", "name": "Demo scooter", "category_slug": "scooters", "city": "Kakinada", "daily_rate_inr": 450, "quantity_total": 4, "active": True},
    {"item_id": "RV-COMM-001", "name": "Demo commercial vehicle", "category_slug": "commercial_vehicles", "city": "Vijayawada", "daily_rate_inr": 2500, "quantity_total": 1, "active": True},
    {"item_id": "RV-OTHER-001", "name": "Demo rental equipment", "category_slug": "other", "city": "Rajahmundry", "daily_rate_inr": 300, "quantity_total": 2, "active": True},
]

def connect():
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    return client, client[DB_NAME]

def setup_indexes(db):
    db.categories.create_index("slug", unique=True)
    db.rental_items.create_index("item_id", unique=True)
    db.bookings.create_index("booking_id", unique=True)
    db.bookings.create_index([("item_id", 1), ("pickup_at", 1), ("return_at", 1), ("status", 1)])

def seed_demo_data(db):
    for row in CATEGORIES:
        db.categories.update_one({"slug": row["slug"]}, {"$setOnInsert": row}, upsert=True)
    for row in DEMO_ITEMS:
        db.rental_items.update_one({"item_id": row["item_id"]}, {"$setOnInsert": row}, upsert=True)

def search_items(db, category=None, city=None, max_daily_rate_inr=None):
    query = {"active": True}
    if category:
        query["category_slug"] = category.lower()
    if city:
        query["city"] = {"$regex": f"^{city}$", "$options": "i"}
    if max_daily_rate_inr is not None:
        query["daily_rate_inr"] = {"$lte": float(max_daily_rate_inr)}
    return list(db.rental_items.find(query, {"_id": 0}).limit(100))

def available_quantity(db, item, pickup_at, return_at):
    if pickup_at.tzinfo is None or return_at.tzinfo is None:
        raise ValueError("Pickup and return datetimes must include a timezone.")
    pickup_at = pickup_at.astimezone(timezone.utc)
    return_at = return_at.astimezone(timezone.utc)
    if return_at <= pickup_at:
        raise ValueError("Return must be later than pickup.")
    overlaps = db.bookings.find({
        "item_id": item["item_id"],
        "status": "CONFIRMED",
        "pickup_at": {"$lt": return_at},
        "return_at": {"$gt": pickup_at},
    })
    reserved = sum(int(row.get("quantity", 1)) for row in overlaps)
    return max(0, int(item["quantity_total"]) - reserved)

def calculate_quote(item, days, quantity=1):
    if days < 1 or quantity < 1:
        raise ValueError("Days and quantity must be positive.")
    total = round(float(item["daily_rate_inr"]) * days * quantity, 2)
    return {"daily_rate_inr": float(item["daily_rate_inr"]), "days": days,
            "quantity": quantity, "total_inr": total}

def create_booking(db, item, customer_name, customer_contact, pickup_at, return_at,
                   quantity=1, payment_mode="offline", consent=False):
    if consent is not True:
        raise ValueError("Customer consent is required.")
    if payment_mode not in {"online", "offline"}:
        raise ValueError("Payment mode must be online or offline.")
    available = available_quantity(db, item, pickup_at, return_at)
    if quantity > available:
        raise ValueError(f"Only {available} item(s) are available for those dates.")
    booking = {
        "booking_id": "RV-" + uuid4().hex[:10].upper(),
        "item_id": item["item_id"],
        "customer_name": customer_name,
        "customer_contact": customer_contact,
        "pickup_at": pickup_at.astimezone(timezone.utc),
        "return_at": return_at.astimezone(timezone.utc),
        "quantity": quantity,
        "payment_mode": payment_mode,
        "payment_status": "UNPAID",
        "status": "CONFIRMED",
        "created_at": datetime.now(timezone.utc),
    }
    db.bookings.insert_one(booking)
    booking.pop("_id", None)
    return booking

def main():
    client = None
    try:
        client, db = connect()
        setup_indexes(db)
        seed_demo_data(db)
        print("MongoDB connected. Demo catalogue is ready.")
        for row in db.categories.find({}, {"_id": 0}):
            print(f"- {row['name']}")
        print("\nRental items:")
        for row in search_items(db):
            print(f"- {row['name']} | {row['city']} | INR {row['daily_rate_inr']}/day | {row['item_id']}")
        print("\nFunctions ready: search_items, available_quantity, calculate_quote, create_booking.")
        print("Demo inventory must be replaced with real owner-managed listings.")
    except (PyMongoError, ValueError) as error:
        print(f"Day 4 could not connect: {type(error).__name__}: {error}")
    finally:
        if client:
            client.close()

if __name__ == "__main__":
    main()
