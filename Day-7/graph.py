"""Day 7: injectable LangGraph workflow for real RentVerse business tools."""
from typing import TypedDict,Literal
from langgraph.graph import StateGraph,START,END
class RentalState(TypedDict,total=False):
    message:str
    intent:str
    details:dict
    consent:bool
    result:dict
    response:str

def build_workflow(classify,extract,search_tool,availability_tool,quote_tool,booking_tool,policy_tool,support_tool):
    def classify_node(s): return {"intent":classify(s["message"])}
    def route(s)->Literal["search","booking","policy","support"]:
        i=s.get("intent","support")
        return "search" if i=="rental_search" else "booking" if i=="booking" else "policy" if i=="policy" else "support"
    def extract_node(s): return {"details":extract(s["message"])}
    def search_node(s): return {"result":search_tool(s["details"])}
    def booking_node(s):
        d=s["details"]; availability=availability_tool(d)
        if not availability.get("available"): return {"result":availability,"response":"Requested quantity is unavailable for those dates."}
        q=quote_tool(d)
        if not s.get("consent"): return {"result":{"availability":availability,"quote":q},"response":"Please review the quote and explicitly confirm before booking."}
        return {"result":booking_tool(d,consent=True)}
    def policy_node(s): return {"result":policy_tool(s["message"])}
    def support_node(s): return {"result":support_tool(s["message"])}
    def finish(s): return {} if s.get("response") else {"response":str(s.get("result",{}))}
    g=StateGraph(RentalState)
    for n,f in [("classify",classify_node),("extract",extract_node),("search",search_node),("booking",booking_node),("policy",policy_node),("support",support_node),("finish",finish)]: g.add_node(n,f)
    g.add_edge(START,"classify"); g.add_conditional_edges("classify",route,{"search":"extract","booking":"extract","policy":"policy","support":"support"})
    g.add_conditional_edges("extract",lambda s:"search" if s["intent"]=="rental_search" else "booking",{"search":"search","booking":"booking"})
    for n in ("search","booking","policy","support"): g.add_edge(n,"finish")
    g.add_edge("finish",END); return g.compile()
