"""RentVerse REST API. Run: uvicorn app.main:app --reload"""
from fastapi import FastAPI, HTTPException, Query
from pymongo.errors import DuplicateKeyError, PyMongoError
from app.config import get_settings
from app.database import get_db, ensure_indexes
from app.schemas import CategoryCreate, RentalItemCreate, BookingCreate, AvailabilityRequest, QuoteRequest
from app.services import available_quantity, calculate_quote, create_booking_request
from app.notifications import notify_owner_new_request

settings = get_settings()
app = FastAPI(title=settings.app_name, version="1.0.0",
              description="Multi-category rental catalogue and booking-request API.")

@app.on_event("startup")
def startup():
    try:
        ensure_indexes()
    except PyMongoError:
        # Keep docs accessible during local setup; endpoints report DB errors.
        pass

@app.get("/")
def root():
    return {"name": "RentVerse", "status": "running",
            "docs": "/docs", "categories": "/categories"}

@app.get("/health")
def health():
    try:
        get_db().command("ping")
        return {"status": "ok", "database": "connected"}
    except PyMongoError:
        raise HTTPException(status_code=503, detail="MongoDB is not connected.")

@app.get("/categories")
def list_categories():
    try:
        return list(get_db().categories.find({"enabled": True}, {"_id": 0}))
    except PyMongoError:
        raise HTTPException(status_code=503, detail="Database unavailable.")

@app.post("/categories", status_code=201)
def add_category(payload: CategoryCreate):
    row = {**payload.model_dump(), "enabled": True}
    try:
        get_db().categories.insert_one(row)
        return row
    except DuplicateKeyError:
        raise HTTPException(status_code=409, detail="Category slug already exists.")
    except PyMongoError:
        raise HTTPException(status_code=503, detail="Database unavailable.")

@app.post("/items", status_code=201)
def add_item(payload: RentalItemCreate):
    db = get_db()
    if not db.categories.find_one({"slug": payload.category_slug, "enabled": True}):
        raise HTTPException(status_code=400, detail="Create or enable the category first.")
    row = payload.model_dump()
    try:
        db.rental_items.insert_one(row)
        return row
    except DuplicateKeyError:
        raise HTTPException(status_code=409, detail="Item ID already exists.")
    except PyMongoError:
        raise HTTPException(status_code=503, detail="Database unavailable.")

@app.get("/items")
def search_items(category: str | None = None, city: str | None = None,
                 max_daily_rate_inr: float | None = Query(default=None, ge=0)):
    query = {"active": True}
    if category:
        query["category_slug"] = category.lower()
    if city:
        query["city"] = {"$regex": f"^{city}$", "$options": "i"}
    if max_daily_rate_inr is not None:
        query["daily_rate_inr"] = {"$lte": max_daily_rate_inr}
    try:
        return list(get_db().rental_items.find(query, {"_id": 0}).limit(100))
    except PyMongoError:
        raise HTTPException(status_code=503, detail="Database unavailable.")

@app.post("/availability")
def check_availability(payload: AvailabilityRequest, item_id: str):
    db = get_db()
    item = db.rental_items.find_one({"item_id": item_id, "active": True})
    if not item:
        raise HTTPException(status_code=404, detail="Rental item not found.")
    try:
        available = available_quantity(db, item_id, payload.pickup_at,
                                       payload.return_at, int(item.get("quantity_total", 1)))
        return {"item_id": item_id, "available_quantity": available,
                "requested_quantity": payload.quantity,
                "available": available >= payload.quantity,
                "note": "Availability is based on current database records; owner confirmation is still required."}
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

@app.post("/quote")
def quote(payload: QuoteRequest):
    item = get_db().rental_items.find_one({"item_id": payload.item_id, "active": True})
    if not item:
        raise HTTPException(status_code=404, detail="Rental item not found.")
    return {"item_id": payload.item_id,
            **calculate_quote(item["daily_rate_inr"], payload.days, payload.quantity)}

@app.post("/bookings", status_code=201)
def request_booking(payload: BookingCreate):
    try:
        booking = create_booking_request(get_db(), payload.model_dump())
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except PyMongoError:
        raise HTTPException(status_code=503, detail="Could not save booking request.")
    email_sent = notify_owner_new_request(booking)
    return {"booking": booking, "owner_email_sent": email_sent,
            "message": "Request saved as PENDING_OWNER. It is not a confirmed booking."}

@app.get("/bookings/{booking_id}")
def get_booking(booking_id: str):
    row = get_db().bookings.find_one({"booking_id": booking_id}, {"_id": 0})
    if not row:
        raise HTTPException(status_code=404, detail="Booking not found.")
    return row
