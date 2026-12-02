# Day 4 — MongoDB Rental Catalogue and Booking API

This day builds the MongoDB data model and reusable business rules for all rental categories.

Collections: `categories`, `rental_items`, `bookings`, and (planned) `customers`.

Run the API from the repository root: `uvicorn app.main:app --reload`.

Endpoints:
- `GET /categories`, `POST /categories`
- `POST /items`, `GET /items`
- `POST /availability?item_id=...`
- `POST /quote`
- `POST /bookings`
- `GET /bookings/{booking_id}`

After a successful availability check and explicit customer consent, the starter API immediately creates a `CONFIRMED` booking. Payment remains `UNPAID` until a verified gateway webhook is implemented. SMTP owner email is optional and requires credentials.

For production, make inventory reservation atomic (transaction or atomic hold) to prevent two simultaneous customers from reserving the same last unit.
