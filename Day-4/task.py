"""Day 4: MongoDB catalogue and instant-confirmation rental booking prototype."""
import os
from datetime import datetime, timezone
from uuid import uuid4
from pymongo import MongoClient
from pymongo.errors import PyMongoError

URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGODB_DATABASE", "rentverse")
CATEGORIES = [
    {"slug":"bikes","name":"Bikes"},
    {"slug":"cars","name":"Cars"},
    {"slug":"scooters","name":"Scooters"},
    {"slug":"commercial_vehicles","name":"Commercial Vehicles"},
    {"slug":"other","name":"Other Rental Items"},
]
DEMO_ITEMS = [
    {"item_id":"RV-BIKE-001","name":"Demo commuter bike","category_slug":"bikes","city":"Rajahmundry","daily_rate_inr":500,"quantity_total":3,"active":True},
    {"item_id":"RV-CAR-001","name":"Demo hatchback","category_slug":"cars","city":"Amalapuram","daily_rate_inr":1800,"quantity_total":2,"active":True},
    {"item_id":"RV-SCOOTER-001","name":"Demo scooter","category_slug":"scooters","city":"Kakinada","daily_rate_inr":450,"quantity_total":4,"active":True},
    {"item_id":"RV-COMM-001","name":"Demo commercial vehicle","category_slug":"commercial_vehicles","city":"Vijayawada","daily_rate_inr":2500,"quantity_total":1,"active":True},
    {"item_id":"RV-OTHER-001","name":"Demo rental equipment","category_slug":"other","city":"Rajahmundry","daily_rate_inr":300,"quantity_total":2,"active":True},
]

def connect():
    client = MongoClient(URI, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    return client, client[DB_NAME]

def setup(db):
    db.categories.create_index("slug", unique=True)
    db.rental_items.create_index("item_id", unique=True)
    db.bookings.create_index("booking_id", unique=True)
    for item in CATEGORIES:
        db.categories.update_one({"slug":item["slug"]},{"$setOnInsert":item},upsert=True)
    for item in DEMO_ITEMS:
        db.rental_items.update_one({"item_id":item["item_id"]},{"$setOnInsert":item},upsert=True)

def search_items(db, category=None, city=None, max_daily_rate_inr=None):
    query={"active":True}
    if category: query["category_slug"]=category
    if city: query["city"]={"$regex":f"^{city}$","$options":"i"}
    if max_daily_rate_inr is not None: query["daily_rate_inr"]={"$lte":float(max_daily_rate_inr)}
    return list(db.rental_items.find(query,{"_id":0}).limit(100))

def available_quantity(db,item_id,pickup_at,return_at):
    if pickup_at.tzinfo is None or return_at.tzinfo is None or return_at<=pickup_at:
        raise ValueError("Use timezone-aware dates; return must be after pickup.")
    item=db.rental_items.find_one({"item_id":item_id,"active":True})
    if not item: return 0
    overlaps=db.bookings.find({"item_id":item_id,"status":"CONFIRMED",
        "pickup_at":{"$lt":return_at.astimezone(timezone.utc)},
        "return_at":{"$gt":pickup_at.astimezone(timezone.utc)}})
    reserved=sum(int(x.get("quantity",1)) for x in overlaps)
    return max(0,int(item["quantity_total"])-reserved)

def quote(item,days,quantity=1):
    if days<1 or quantity<1: raise ValueError("Days and quantity must be positive.")
    return {"daily_rate_inr":item["daily_rate_inr"],"days":days,"quantity":quantity,
            "total_inr":round(float(item["daily_rate_inr"])*days*quantity,2)}

def create_booking(db,item_id,customer_name,customer_contact,pickup_at,return_at,
                   quantity=1,payment_mode="offline",consent=False):
    if not consent: raise ValueError("Customer must approve the booking summary.")
    if payment_mode not in {"online","offline"}: raise ValueError("Payment mode must be online or offline.")
    item=db.rental_items.find_one({"item_id":item_id,"active":True})
    if not item: raise ValueError("Rental item not found or inactive.")
    available=available_quantity(db,item_id,pickup_at,return_at)
    if quantity<1 or quantity>available: raise ValueError(f"Only {available} unit(s) are available.")
    booking={"booking_id":"RV-"+uuid4().hex[:10].upper(),"item_id":item_id,
        "customer_name":customer_name,"customer_contact":customer_contact,
        "pickup_at":pickup_at.astimezone(timezone.utc),"return_at":return_at.astimezone(timezone.utc),
        "quantity":quantity,"payment_mode":payment_mode,"payment_status":"UNPAID",
        "status":"CONFIRMED","created_at":datetime.now(timezone.utc)}
    db.bookings.insert_one(booking)
    booking.pop("_id",None)
    return booking

if __name__=="__main__":
    client=None
    try:
        client,db=connect(); setup(db)
        print("Connected to RentVerse MongoDB. Demo catalogue:")
        for item in search_items(db):
            print(f"{item['item_id']} | {item['name']} | {item['category_slug']} | {item['city']} | INR {item['daily_rate_inr']}/day")
        print("Booking helpers ready: available_quantity(), quote(), create_booking().")
    except (PyMongoError,ValueError) as exc:
        print(f"Database setup failed: {type(exc).__name__}: {exc}")
    finally:
        if client: client.close()
