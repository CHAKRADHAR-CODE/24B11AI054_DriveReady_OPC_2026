"""Day 2: classify intent and extract structured RentVerse rental enquiries."""
import os
from typing import Literal
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq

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

def extract_enquiry(message: str) -> RentalEnquiry:
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("Set GROQ_API_KEY before running Day 2.")
    if not message.strip():
        raise ValueError("Message cannot be empty.")
    llm = ChatGroq(model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0)
    extractor = llm.with_structured_output(RentalEnquiry)
    prompt = ("Extract this RentVerse enquiry. Supported categories: bikes, cars, scooters, "
              "commercial_vehicles, other. Understand Telugu, English, and Hindi. Do not infer "
              "missing values. List missing details needed for a booking. Customer message: " + message)
    return extractor.invoke(prompt)

if __name__ == "__main__":
    print("RentVerse Day 2 — type exit to stop")
    while True:
        message = input("\nCustomer: ").strip()
        if message.lower() in {"exit", "quit"}:
            break
        try:
            print(extract_enquiry(message).model_dump_json(indent=2))
        except Exception as exc:
            print(f"Could not extract enquiry: {type(exc).__name__}: {exc}")
