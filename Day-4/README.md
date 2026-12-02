# Day 4 — MongoDB Rental Catalogue and Booking

This day connects RentVerse to MongoDB and stores rental categories, inventory items, and bookings.

## What it covers
- Five rental categories: bikes, cars, scooters, commercial vehicles, and other items.
- A central MongoDB database with `categories`, `rental_items`, and `bookings` collections.
- Search by category and city.
- Check available quantity for pickup and return dates.
- Calculate a rental quote from the daily rate.
- After availability is checked and the customer gives consent, create a booking with status `CONFIRMED` immediately.
- Keep payment status as `UNPAID` until a real payment is verified. Both online and offline payment modes can be selected.

## Run it

1. Install the MongoDB Python library: `pip install pymongo`.
2. Start MongoDB locally, or create a MongoDB Atlas database.
3. If using Atlas, set the `MONGODB_URI` environment variable to your connection string.
4. From the repository folder, run: `python Day-4/task.py`.

The script connects to MongoDB and inserts sample categories and rental items. The sample data is only for learning; replace it with the owner's real inventory.

## Important

This Day-4 exercise is a learning script, not a public booking service. Its availability check followed by insert is not atomic under simultaneous requests. Before real bookings, add an atomic inventory hold or MongoDB transaction, customer authentication, and verified payment webhooks. Never mark an online payment as paid based only on a browser redirect or chat message.
