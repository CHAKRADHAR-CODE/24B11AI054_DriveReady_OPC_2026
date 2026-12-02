"""Day 3: multilingual RentVerse customer support with short-term memory."""
import os
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

SYSTEM = """You are RentVerse customer support. We rent bikes, cars, scooters,
commercial vehicles, and other rental items. Reply in the customer's language
(Telugu, English, or Hindi). Help with searching, availability, pricing, booking,
changes, cancellations, and general questions. Ask for missing category, city,
pickup/return date and time, quantity, and budget only when needed.
This exercise has no live inventory, booking, payment, or policy connection.
Never invent rates, offers, stock, availability, or policy. Never claim success.
Never request passwords, OTPs, PINs, CVVs, or full card details. Be concise."""

def create_support():
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("Set GROQ_API_KEY before running Day 3.")
    llm = ChatGroq(model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0.2)
    history = []
    def reply(message: str) -> str:
        if not message.strip():
            raise ValueError("Message cannot be empty.")
        result = llm.invoke([SystemMessage(content=SYSTEM), *history[-12:], HumanMessage(content=message.strip())])
        answer = str(result.content)
        history.extend([HumanMessage(content=message.strip()), AIMessage(content=answer)])
        del history[:-12]
        return answer
    def reset():
        history.clear()
    return reply, reset

if __name__ == "__main__":
    ask, reset = create_support()
    print("RentVerse Support — type reset or exit")
    while True:
        msg = input("\nYou: ").strip()
        if msg.lower() in {"exit", "quit"}:
            break
        if msg.lower() == "reset":
            reset()
            print("Memory cleared.")
            continue
        try:
            print("\nRentVerse:", ask(msg))
        except Exception as exc:
            print(type(exc).__name__, exc)
