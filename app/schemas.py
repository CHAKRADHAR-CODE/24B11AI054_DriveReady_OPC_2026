"""Validated API request and response models."""
from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict, field_validator

CategorySlug = str

class CategoryCreate(BaseModel):
    slug: str = Field(min_length=2, max_length=50, pattern=r"^[a-z0-9_-]+$")
    name: str = Field(min_length=2, max_length=80)
    description: str = ""

class RentalItemCreate(BaseModel):
    item_id: str = Field(min_length=3, max_length=40)
    name: str = Field(min_length=2, max_length=120)
    category_slug: str
    description: str = ""
    city: str = Field(min_length=2, max_length=100)
    daily_rate_inr: float = Field(gt=0)
    quantity_total: int = Field(default=1, ge=1, le=1000)
    attributes: dict = Field(default_factory=dict)
    active: bool = True

class RentalItemOut(RentalItemCreate):
    model_config = ConfigDict(from_attributes=True)

class AvailabilityRequest(BaseModel):
    pickup_at: datetime
    return_at: datetime
    quantity: int = Field(default=1, ge=1, le=100)

    @field_validator("return_at")
    @classmethod
    def validate_return_after_pickup(cls, value, info):
        pickup = info.data.get("pickup_at")
        if pickup and value <= pickup:
            raise ValueError("return_at must be later than pickup_at")
        return value

class BookingCreate(AvailabilityRequest):
    item_id: str
    customer_name: str = Field(min_length=2, max_length=100)
    customer_contact: str = Field(min_length=5, max_length=120)
    language: Literal["Telugu", "English", "Hindi"] = "English"
    payment_mode: Literal["online", "offline"] = "offline"
    consent: bool

class QuoteRequest(BaseModel):
    item_id: str
    days: int = Field(ge=1, le=365)
    quantity: int = Field(default=1, ge=1, le=100)
