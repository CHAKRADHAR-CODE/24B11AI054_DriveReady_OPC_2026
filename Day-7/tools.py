"""Day 7: reusable MongoDB rental business tools."""
from datetime import timezone

def search_rentals(db,category=None,city=None,max_daily_rate_inr=None):
    q={"active":True}
    if category: q["category_slug"]=category
    if city: q["city"]={"$regex":f"^{city}$","$options":"i"}
    if max_daily_rate_inr is not None: q["daily_rate_inr"]={"$lte":float(max_daily_rate_inr)}
    return list(db.rental_items.find(q,{"_id":0}).limit(100))

def check_availability(db,item_id,pickup_at,return_at,quantity=1):
    if pickup_at.tzinfo is None or return_at.tzinfo is None or return_at<=pickup_at: raise ValueError("Provide a valid timezone-aware rental period.")
    item=db.rental_items.find_one({"item_id":item_id,"active":True})
    if not item: return {"available":False,"remaining":0}
    rows=db.bookings.find({"item_id":item_id,"status":"CONFIRMED","pickup_at":{"$lt":return_at.astimezone(timezone.utc)},"return_at":{"$gt":pickup_at.astimezone(timezone.utc)}})
    used=sum(int(x.get("quantity",1)) for x in rows); remaining=max(0,int(item["quantity_total"])-used)
    return {"available":remaining>=quantity,"remaining":remaining,"requested":quantity}

def calculate_quote(daily_rate_inr,days,quantity=1):
    if daily_rate_inr<0 or days<1 or quantity<1: raise ValueError("Invalid quote inputs.")
    return {"daily_rate_inr":daily_rate_inr,"days":days,"quantity":quantity,"total_inr":round(daily_rate_inr*days*quantity,2)}

def create_confirmed_booking(db,document,consent):
    if consent is not True: raise ValueError("Explicit customer consent is required.")
    # Add atomic inventory transaction/hold before production use.
    document["status"]="CONFIRMED"; document.setdefault("payment_status","UNPAID")
    result=db.bookings.insert_one(document); document["_id"]=str(result.inserted_id)
    return document
