"""Day 4: MongoDB catalogue, availability, quotes, and instant booking.

Install: pip install pymongo
Set MONGODB_URI if you use MongoDB Atlas. The default is local MongoDB.
Run: python Day-4/task.py
"""
import os
from datetime import datetime, timezone
from uuid import uuid4
from pymongo import MongoClient
from pymongo.errors import PyMongoError

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("MONGODB_DATABASE", "rentverse")
CATEGORIES = [
    {"slug": "bikes", "name": "Bikes"},
    {"slug": "cars", "name": "Cars"},
    {"slug": "scooters", "name": "Scooters"},
    {"slug": "commercial_vehicles", "name": "Commercial Vehicles"},
    {"slug": "other", "name": "Other Rental Items"},
]
SAMPLE_ITEMS = [
    {"item_id": "RV-BIKE-001", "name": "Example commuter bike", "category_slug": "bikes", "city": "Rajahmundry", "daily_rate_inr": 500, "quantity_total": 3, "active": True},
    {"item_id": "RV-CAR-001", "name": "Example hatchback", "category_slug": "cars", "city": "Amalapuram", "daily_rate_inr": 1800, "quantity_total": 2, "active": True},
    {"item_id": "RV-SCOOTER-001", "name": "Example scooter", "category_slug": "scooters", "city": "Kakinada", "daily_rate_inr": 450, "quantity_total": 4, "active": True},
    {"item_id": "RV-COMM-001", "name": "Example commercial vehicle", "category_slug": "commercial_vehicles", "city": "Vijayawada", "daily_rate_inr": 2500, "quantity_total": 1, "active": True},
    {"item_id": "RV-OTHER-001", "name": "Example rental equipment", "category_slug": "other", "city": "Rajahmundry", "daily_rate_inr": 300, "quantity_total": 2, "active": True},
]

def connect_database():
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    return client, client[DATABASE_NAME]

def load_sample_data(db):
    for category in CATEGORIES:
        db.categories.update_one({"slug": category["slug"]}, {"$set": category}, upsert=True)
    for item in SAMPLE_ITEMS:
        db.rental_items.update_one({"item_id": item["item_id"]}, {"$set": item}, upsert=True)

def search_items(db, category=None, city=None):
    query = {"active": True}
    if category:
        query["category_slug"] = category.lower()
    if city:
        query["city"] = {"$regex": f"^{city}$", "$options": "i"}
    return list(db.rental_items.find(query, {"_id": 0}))

def available_quantity(db, item, pickup_at, return_at):
    if return_at <= pickup_at:
        raise ValueError("Return time must be later than pickup time.")
    overlapping = db.bookings.find({
        "item_id": item["item_id"],
        "status": "CONFIRMED",
        "pickup_at": {"$lt": return_at},
        "return_at": {"$gt": pickup_at},
    })
    reserved = sum(int(row.get("quantity", 1)) for row in overlapping)
    return max(0, int(item["quantity_total"]) - reserved)

def calculate_quote(item, days, quantity=1):
    if days < 1 or quantity < 1:
        raise ValueError("Days and quantity must be at least one.")
    return round(float(item["daily_rate_inr"]) * days * quantity, 2)

def create_booking(db, item, customer_name, customer_contact, pickup_at, return_at,
                   quantity=1, payment_mode="offline", consent=False):
    if consent is not True:
        raise ValueError("Customer consent is required before booking.")
    if payment_mode not in {"online", "offline"}:
        raise ValueError("Payment mode must be online or offline.")
    available = available_quantity(db, item, pickup_at, return_at)
    if quantity > available:
        raise ValueError(f"Only {available} unit(s) are available for these dates.")
    booking = {
        "booking_id": "RV-" + uuid4().hex[:10].upper(),
        "item_id": item["item_id"],
        "customer_name": customer_name,
        "customer_contact": customer_contact,
        "pickup_at": pickup_at,
        "return_at": return_at,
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
        client, db = connect_database()
        load_sample_data(db)
        print("MongoDB connected. Sample catalogue loaded.")
        print("Available categories:")
        for category in db.categories.find({}, {"_id": 0}):
            print(f"- {category['name']} ({category['slug']})")
        print("\nSample rental items:")
        for item in search_items(db):
            print(f"- {item['name']} | {item['city']} | Rs.{item['daily_rate_inr']}/day | ID: {item['item_id']}")
        print("\nThis is a learning demo. Edit the sample dates and customer details in main() to test a booking.")
    except (PyMongoError, ValueError) as error:
        print(f"Could not run Day 4: {type(error).__name__}: {error}")
    finally:
        if client:
            client.close()

if __name__ == "__main__":
    main()
