# Day 3 — Multilingual Customer Support and Conversation Memory

**Goal:** provide consistent customer support while remembering recent messages in the current chat.

The assistant supports RentVerse categories: bikes, cars, scooters, commercial vehicles, and other rental items. It should reply in Telugu, English, or Hindi matching the customer.

## Learning points
- Maintain short-term chat history.
- Ask only for missing booking details.
- Explain search, availability, price, booking, modification, and cancellation steps.
- Avoid inventing inventory, rates, offers, or rental policies.
- Respect privacy and never request passwords, OTPs, PINs, CVVs, or full card details.

## Run
Set `GROQ_API_KEY`, then run `python Day-3/task.py`. Enter `reset` to clear the current conversation and `exit` to stop.

Use `test.csv` as the manual evaluation set. This assistant does not call the database or create bookings.
