# Day 4 — MongoDB Rental Catalogue, Availability, Quote, and Booking

## Objective
Use MongoDB as RentVerse's central database for categories, rental listings, and bookings.

## Collections
- `categories`: bikes, cars, scooters, commercial vehicles, and other items.
- `rental_items`: item ID, category, name, city, description, daily INR rate, quantity, attributes, and active status.
- `bookings`: booking ID, customer contact, item, rental period, quantity, booking status, and payment status.

## Booking sequence
1. Search real active inventory.
2. Check overlapping bookings for the requested period and quantity.
3. Calculate the quote from the stored daily rate.
4. Show the complete booking summary and request explicit customer consent.
5. Recheck availability and immediately save status `CONFIRMED` when enough stock exists.
6. Keep payment as `UNPAID` until offline collection or a verified online payment callback.

## Run
Install `pymongo`, start local MongoDB or set `MONGODB_URI`, then run `python Day-4/task.py`.

The script seeds clearly labelled demo items. Replace them with owner-approved inventory. This is a learning prototype: its check-then-insert flow is not concurrency-safe for production. Add atomic inventory holds/transactions, authentication, idempotency, verified payment webhooks, and production monitoring before launch.
