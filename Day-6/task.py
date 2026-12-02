"""Day 6: LangGraph intent router and specialist response nodes for RentVerse."""
import os
from typing import TypedDict,Literal
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph,START,END
class ChatState(TypedDict,total=False):
    message:str
    intent:str
    reply:str
class Intent(BaseModel):
    intent:Literal["rental_search","booking","policy","general"]
def build_graph():
    if not os.getenv("GROQ_API_KEY"): raise RuntimeError("Set GROQ_API_KEY before running Day 6.")
    llm=ChatGroq(model=os.getenv("GROQ_MODEL","openai/gpt-oss-120b"),temperature=0)
    classifier=llm.with_structured_output(Intent)
    def classify(s):
        x=classifier.invoke("Classify as rental_search, booking, policy, or general. RentVerse categories: bikes, cars, scooters, commercial vehicles, other. Message: "+s["message"])
        return {"intent":x.intent}
    def choose(s)->Literal["rental_search","booking","policy","general"]: return s.get("intent","general")
    def agent(role):
        def run(s):
            p=(f"You are RentVerse {role}. Support Telugu, English, Hindi. Categories: bikes, cars, scooters, commercial vehicles, other. Never invent prices, offers, policies, stock, or availability. This demo is not connected to live systems. Never claim a booking or payment succeeded. Booking requires live availability recheck and customer consent. Message: "+s["message"])
            return {"reply":str(llm.invoke(p).content)}
        return run
    g=StateGraph(ChatState); g.add_node("classify",classify)
    names=("rental_search","booking","policy","general")
    for n in names: g.add_node(n,agent(n))
    g.add_edge(START,"classify"); g.add_conditional_edges("classify",choose,{n:n for n in names})
    for n in names: g.add_edge(n,END)
    return g.compile()
if __name__=="__main__":
    try:
        app=build_graph(); print("RentVerse assistant — type exit to stop")
        while True:
            msg=input("\nYou: ").strip()
            if msg.lower() in {"exit","quit"}: break
            try:
                r=app.invoke({"message":msg}); print(f"\n[{r['intent']}] {r['reply']}")
            except Exception as e: print(type(e).__name__,e)
    except RuntimeError as e: print(e)
