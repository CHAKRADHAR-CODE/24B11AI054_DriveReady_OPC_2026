"""Day 2: classify customer intent and extract structured rental requirements."""
import os
from typing import Literal
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

class RentalEnquiry(BaseModel):
    intent: Literal["search", "availability", "pricing", "booking", "modification", "cancellation", "general"]
    category: Literal["bikes", "cars", "scooters", "commercial_vehicles", "other"] | None = None
    item_description: str | None = None
    pickup_city: str | None = None
    pickup_datetime: str | None = None
    return_datetime: str | None = None
    quantity: int | None = Field(default=None, ge=1)
    daily_budget_inr: float | None = Field(default=None, ge=0)
    language: Literal["Telugu", "English", "Hindi", "Other"] = "Other"
    missing_information: list[str] = Field(default_factory=list)

def build_extractor():
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("Set GROQ_API_KEY before running Day 2.")
    llm = ChatGroq(model=MODEL, temperature=0)
    return llm.with_structured_output(RentalEnquiry)

def extract_enquiry(message: str) -> RentalEnquiry:
    if not message.strip():
        raise ValueError("Enter a customer message.")
    extractor = build_extractor()
    instruction = (
        "Extract the customer's rental enquiry into the schema. Categories: bikes, cars, "
        "scooters, commercial_vehicles, other. Understand Telugu, English, and Hindi. "
        "Do not invent unknown values. Add every missing booking detail to missing_information. "
        "Message: " + message
    )
    return extractor.invoke(instruction)

if __name__ == "__main__":
    print("RentVerse Day 2 — Intent and Rental Enquiry Extractor")
    while True:
        message = input("\nCustomer: ").strip()
        if message.lower() in {"exit", "quit"}:
            break
        try:
            print(extract_enquiry(message).model_dump_json(indent=2))
        except Exception as error:
            print(f"Extraction failed: {type(error).__name__}: {error}")
