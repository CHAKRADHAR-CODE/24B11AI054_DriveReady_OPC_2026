# Day 4 — MongoDB Rental Catalogue and Booking API

Day 4 introduces the central MongoDB data model and reusable business rules. Run the full API from the repository root using `uvicorn app.main:app --reload`.

Collections:
- `categories`: dynamic owner-managed categories.
- `rental_items`: item ID, category, city, daily rate, quantity, attributes and active status.
- `bookings`: requested rental window, quantity, customer, payment preference and booking/payment status.
- `customers`: reserved for minimal customer profiles in a later iteration.

Endpoints: `GET /categories`, `POST /categories`, `POST /items`, `GET /items`, `POST /availability`, `POST /quote`, `POST /bookings`, `GET /bookings/{booking_id}`.

A booking is saved as `PENDING_OWNER`. Online payment is not marked paid until a verified payment-provider callback exists. SMTP owner email is optional and requires configuration.
