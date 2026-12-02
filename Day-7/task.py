"""Day 7: demonstrate the RentVerse quote calculation tool."""
from tools import calculate_quote

def main():
    item={"name":"Example scooter","category":"scooters","daily_rate_inr":450}
    print("RentVerse Day 7 — quote tool")
    print(item["name"],calculate_quote(item["daily_rate_inr"],days=2,quantity=1))
    print("Real quotes must use MongoDB's current listing rate.")
    print("A booking must recheck availability, obtain consent, and then save CONFIRMED.")
    print("Owner notification is sent only after the booking is stored successfully.")
if __name__=="__main__": main()
