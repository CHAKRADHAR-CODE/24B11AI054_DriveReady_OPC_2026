"""RentVerse Day 1: multilingual rental assistant (Google Colab)."""
import os
from google.colab import userdata
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

api_key = userdata.get("GROQ_API_KEY")
if not api_key:
    raise ValueError("Add GROQ_API_KEY to Colab Secrets.")
os.environ["GROQ_API_KEY"] = api_key
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
system = """You are RentVerse AI for bikes, cars, scooters, commercial vehicles and other rental items.
Reply in Telugu, English or Hindi matching the customer. Ask only for missing rental details:
item/category, city, pickup and return date/time, quantity and budget. This exercise has no
live catalogue, booking, payment, Telegram, Instagram, website or email integration.
Never invent rates or availability or claim a booking is confirmed. Never request OTPs,
PINs, passwords or card details."""
prompt = ChatPromptTemplate.from_messages([
    ("system", system), MessagesPlaceholder("history"), ("human", "{question}")
])
chain = prompt | llm | StrOutputParser()
history = []

def ask(question: str) -> str:
    if not question.strip():
        raise ValueError("Question cannot be empty.")
    answer = chain.invoke({"history": history[-16:], "question": question.strip()})
    history.extend([HumanMessage(content=question), AIMessage(content=answer)])
    return answer

if __name__ == "__main__":
    print("RentVerse AI — type reset or exit")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}: break
        if question.lower() == "reset":
            history.clear()
            print("Memory cleared.")
            continue
        try: print("RentVerse:", ask(question))
        except Exception as exc: print(f"Error: {type(exc).__name__}: {exc}")
