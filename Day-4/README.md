# Day 4 — MongoDB Catalogue, Availability, Quotes, and Instant Booking

**Goal:** use MongoDB as the central source of truth for RentVerse rental inventory and bookings.

## Collections
- `categories`: owner-managed categories.
- `rental_items`: item ID, name, category, city, daily rate, quantity, attributes, and active flag.
- `bookings`: booking ID, item, customer, rental period, quantity, booking status, and payment status.

## Core workflow
1. Search items by category, city, or budget.
2. Check available quantity for the requested pickup/return window.
3. Calculate the rental quote from the stored daily rate.
4. Ask the customer to review the summary and give explicit consent.
5. Recheck availability and create a `CONFIRMED` booking immediately if enough units remain.
6. Keep payment status `UNPAID` until actual offline collection or verified online payment is recorded.

## Run
Install `pymongo`, start local MongoDB or configure `MONGODB_URI` for MongoDB Atlas, then run `python Day-4/task.py`.

The sample inventory in the code is demonstration data. Replace it with the owner's real inventory before use.

**Important:** this day is a learning prototype. The check-then-insert example is not safe for simultaneous production requests. Add atomic inventory reservation/transaction, authentication, idempotency, payment webhook signature verification, and real owner email notifications before public bookings.
