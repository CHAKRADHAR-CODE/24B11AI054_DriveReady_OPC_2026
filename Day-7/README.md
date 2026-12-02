# Day 7 — Rental Tools, Booking Workflow, and Owner Notification

## Objective
Connect the AI agent to real business functions so the model cannot invent business results.

## Tools
1. `search_rentals` — search active inventory by category, city, and budget.
2. `check_availability` — count overlapping confirmed bookings for requested dates and quantity.
3. `calculate_quote` — calculate the total from stored daily rate, duration, and quantity.
4. `create_booking` — require customer consent, recheck stock, and save status `CONFIRMED` immediately.
5. `get_booking` — retrieve status using a booking reference and verified customer identity.
6. `notify_owner` — email the owner after the booking is successfully saved.

## Instant booking rule
No owner approval is needed for a normal booking. After a successful availability recheck and explicit customer consent, confirm immediately. Online and offline payment are supported as choices; payment status remains `UNPAID` until payment is verified or cash is collected.

## Run
Configure MongoDB and Groq environment variables. Run `python Day-7/check_setup.py`, then `python Day-7/task.py`.

Email requires SMTP settings. Never commit secrets. This starter is not production-safe until atomic inventory holds/transactions, authentication, idempotency, and verified payment webhooks are added.
