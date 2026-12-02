"""Core rental business rules. All times must be timezone-aware."""
from datetime import datetime, timezone
from uuid import uuid4
from pymongo.database import Database

ACTIVE_BOOKING_STATUSES = ["CONFIRMED"]

def as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        raise ValueError("Datetime must include a timezone.")
    return value.astimezone(timezone.utc)

def available_quantity(db: Database, item_id: str, pickup_at: datetime,
                       return_at: datetime, quantity_total: int) -> int:
    start, end = as_utc(pickup_at), as_utc(return_at)
    if end <= start:
        raise ValueError("Return time must be later than pickup time.")
    overlapping = db.bookings.find({
        "item_id": item_id,
        "status": {"$in": ACTIVE_BOOKING_STATUSES},
        "pickup_at": {"$lt": end},
        "return_at": {"$gt": start},
    })
    reserved = sum(int(row.get("quantity", 1)) for row in overlapping)
    return max(0, quantity_total - reserved)

def calculate_quote(daily_rate_inr: float, days: int, quantity: int = 1) -> dict:
    if daily_rate_inr <= 0 or days < 1 or quantity < 1:
        raise ValueError("Rate must be positive; days and quantity must be at least one.")
    subtotal = round(float(daily_rate_inr) * days * quantity, 2)
    return {"daily_rate_inr": float(daily_rate_inr), "days": days,
            "quantity": quantity, "subtotal_inr": subtotal,
            "note": "Indicative subtotal only; configured taxes, deposits, fees and offers may change the final amount."}

def create_booking_request(db: Database, payload: dict) -> dict:
    """Confirm immediately after a successful availability check and explicit consent."""
    if payload.get("consent") is not True:
        raise ValueError("Customer consent is required before creating a booking.")
    item = db.rental_items.find_one({"item_id": payload["item_id"], "active": True})
    if not item:
        raise LookupError("Rental item was not found or is inactive.")
    start, end = as_utc(payload["pickup_at"]), as_utc(payload["return_at"])
    if end <= start:
        raise ValueError("Return time must be later than pickup time.")
    requested = int(payload.get("quantity", 1))
    available = available_quantity(db, payload["item_id"], start, end,
                                   int(item.get("quantity_total", 1)))
    if available < requested:
        raise ValueError("Not enough units are available for the selected dates.")
    booking = {
        "booking_id": "RV-" + uuid4().hex[:10].upper(),
        "item_id": payload["item_id"],
        "customer_name": payload["customer_name"],
        "customer_contact": payload["customer_contact"],
        "pickup_at": start, "return_at": end,
        "quantity": requested,
        "language": payload.get("language", "English"),
        "payment_mode": payload.get("payment_mode", "offline"),
        "payment_status": "UNPAID",
        "status": "CONFIRMED",
        "created_at": datetime.now(timezone.utc),
    }
    db.bookings.insert_one(booking)
    booking.pop("_id", None)
    return booking
