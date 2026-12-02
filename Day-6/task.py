"""Day 6: starter LangGraph router for RentVerse requests."""
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from pydantic import BaseModel
import os

class State(TypedDict, total=False):
    message: str
    intent: str
    reply: str

class Intent(BaseModel):
    intent: Literal["rental_search", "booking", "policy", "general"]

llm = ChatGroq(model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0)
classifier = llm.with_structured_output(Intent)

def classify(state: State):
    result = classifier.invoke(
        "Classify the RentVerse customer message as rental_search, booking, policy, or general. "
        "Message: " + state["message"]
    )
    return {"intent": result.intent}

def choose(state: State) -> Literal["rental_search", "booking", "policy", "general"]:
    return state.get("intent", "general")

def specialist(label: str):
    def run(state: State):
        result = llm.invoke(
            f"You are RentVerse's {label} specialist. Support bikes, cars, scooters, "
            "commercial vehicles and other rental items. Reply in Telugu, English or Hindi "
            "matching the user. Never invent inventory, prices, offers or policy. Never "
            "claim a booking is confirmed or payment received. Explain that this graph is "
            "a learning scaffold and ask for missing details. Customer: " + state["message"]
        )
        return {"reply": str(result.content)}
    return run

builder = StateGraph(State)
builder.add_node("classify", classify)
for name in ("rental_search", "booking", "policy", "general"):
    builder.add_node(name, specialist(name))
builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", choose, {
    "rental_search": "rental_search", "booking": "booking",
    "policy": "policy", "general": "general"
})
for name in ("rental_search", "booking", "policy", "general"):
    builder.add_edge(name, END)
graph = builder.compile()

if __name__ == "__main__":
    print("RentVerse LangGraph assistant — type exit to stop")
    while True:
        message = input("\nYou: ").strip()
        if message.lower() in {"exit", "quit"}: break
        try:
            result = graph.invoke({"message": message})
            print(f"\n[{result['intent']}] {result['reply']}")
        except Exception as exc:
            print(f"Error: {type(exc).__name__}: {exc}")
