# Day 2 — Rental Intent Classification and Structured Enquiry

**Goal:** understand what the RentVerse customer wants and convert the message into validated data.

## Intents
`search`, `availability`, `pricing`, `booking`, `modification`, `cancellation`, and `general`.

## Extracted fields
Category, item description, pickup city, pickup date/time, return date/time, quantity, daily budget, language, and missing information.

Supported categories are bikes, cars, scooters, commercial vehicles, and other rental items.

## Run
1. Install packages from the repository `requirements.txt`.
2. Set `GROQ_API_KEY` as an environment variable.
3. Run `python Day-2/task.py`.
4. Enter a natural-language rental enquiry. Type `exit` to stop.

**Safety rule:** never guess dates, prices, stock, or customer details. This day only extracts enquiry data; it does not create bookings or accept payments.
