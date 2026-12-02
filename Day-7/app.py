"""Day 7: minimal API surface for RentVerse rental business tools."""
import os
from datetime import datetime
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from pymongo import MongoClient
app=FastAPI(title="RentVerse Rental Tools API",version="0.1.0")
class SearchRequest(BaseModel):
    category:str|None=None
    city:str|None=None
    max_daily_rate_inr:float|None=Field(default=None,ge=0)

def get_db():
    uri=os.getenv("MONGODB_URI")
    if not uri: raise HTTPException(503,"MONGODB_URI is not configured")
    client=MongoClient(uri,serverSelectionTimeoutMS=4000)
    return client,client[os.getenv("MONGODB_DATABASE","rentverse")]
@app.get("/health")
def health(): return {"service":"rentverse-tools","status":"ok"}
@app.post("/rentals/search")
def search(req:SearchRequest):
    client,db=get_db()
    try:
        q={"active":True}
        if req.category: q["category_slug"]=req.category
        if req.city: q["city"]={"$regex":f"^{req.city}$","$options":"i"}
        if req.max_daily_rate_inr is not None: q["daily_rate_inr"]={"$lte":req.max_daily_rate_inr}
        rows=list(db.rental_items.find(q,{"_id":0}).limit(100))
        return {"count":len(rows),"items":rows}
    finally: client.close()
if __name__=="__main__":
    import uvicorn
    uvicorn.run("app:app",host="127.0.0.1",port=8082,reload=True)
