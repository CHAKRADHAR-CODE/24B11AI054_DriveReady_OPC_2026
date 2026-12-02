"""Day 8: minimal normalized webhook gateway; provider signature checks are required before launch."""
import os
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
app=FastAPI(title="RentVerse Channel Gateway",version="0.1.0")
class ChannelEvent(BaseModel):
    channel:str
    sender_id:str=Field(min_length=1,max_length=200)
    text:str=Field(min_length=1,max_length=5000)
@app.get("/health")
def health(): return {"service":"rentverse-channel-gateway","status":"ok"}
@app.post("/webhook/message")
def receive(event:ChannelEvent):
    if event.channel not in {"telegram","instagram","website"}: raise HTTPException(400,"Unsupported channel")
    # Validate the provider's signature before accepting public webhook traffic.
    # Forward this normalized event to the shared RentVerse agent in the full app.
    return {"accepted":True,"channel":event.channel,"sender_id":event.sender_id,"message":"Connect to the shared RentVerse agent."}
if __name__=="__main__":
    import uvicorn
    uvicorn.run("app:app",host="127.0.0.1",port=int(os.getenv("PORT","8081")),reload=True)
