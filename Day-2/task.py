"""Day 2: classify intents and extract rental enquiry JSON."""
import json, os
from typing import Literal
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
llm = ChatGroq(model=MODEL, temperature=0)

class RentalEnquiry(BaseModel):
    intent: Literal["search", "availability", "pricing", "booking", "modification", "cancellation", "general"]
    category: str | None = None
    item_description: str | None = None
    pickup_city: str | None = None
    pickup_datetime: str | None = None
    return_datetime: str | None = None
    quantity: int | None = Field(default=None, ge=1)
    budget_per_day_inr: float | None = Field(default=None, ge=0)
    language: Literal["Telugu", "English", "Hindi", "other"] = "other"
    missing_information: list[str] = Field(default_factory=list)

extractor = llm.with_structured_output(RentalEnquiry)

def extract_enquiry(message: str) -> RentalEnquiry:
    if not message.strip():
        raise ValueError("Message cannot be empty.")
    return extractor.invoke(
        "Extract a rental enquiry. Categories are bikes, cars, scooters, "
        "commercial vehicles, or other rental items. Do not guess unknown values. "
        "Add missing details to missing_information. Customer message: " + message
    )

if __name__ == "__main__":
    print("RentVerse — Day 2 structured enquiry extractor")
    while True:
        message = input("\nCustomer: ").strip()
        if message.lower() in {"exit", "quit"}: break
        try:
            print(extract_enquiry(message).model_dump_json(indent=2))
        except Exception as exc:
            print(f"Could not extract enquiry: {type(exc).__name__}: {exc}")
