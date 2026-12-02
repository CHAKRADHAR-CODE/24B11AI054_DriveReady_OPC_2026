"""Day 3: multilingual rental customer-support assistant with short-term memory."""
import os
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

llm = ChatGroq(model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0.2)
SYSTEM = """You are RentVerse customer support. Help with bikes, cars, scooters,
commercial vehicles and other rental items. Respond in Telugu, English or Hindi
matching the customer. Ask only for missing information. Never invent inventory,
rates, offers, deposits, availability or policy details. A request is not a confirmed
booking. Never claim to send an email or message. Never request OTPs, PINs, CVVs,
passwords or full card details. Protect customer privacy."""
history = []

def reply(message: str) -> str:
    if not message.strip(): raise ValueError("Message cannot be empty.")
    result = llm.invoke([SystemMessage(content=SYSTEM), *history[-16:], HumanMessage(content=message)])
    answer = str(result.content)
    history.extend([HumanMessage(content=message), AIMessage(content=answer)])
    return answer

def reset(): history.clear()

if __name__ == "__main__":
    print("RentVerse Support — type reset or exit")
    while True:
        msg = input("\nYou: ").strip()
        if msg.lower() in {"exit", "quit"}: break
        if msg.lower() == "reset": reset(); print("Memory cleared."); continue
        try: print("RentVerse:", reply(msg))
        except Exception as exc: print(f"Error: {type(exc).__name__}: {exc}")
