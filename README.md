# RentVerse — AI-Powered Multi-Category Rental Platform

RentVerse is a multilingual rental platform for **bikes, cars, scooters, commercial vehicles, and other rental items**. Customers can discover and rent items through a website and supported chat channels, with an AI assistant that can respond in Telugu, English, and Hindi.

## Features
- Owner-managed categories and rental inventory.
- Search by category, city, dates, budget and item attributes.
- Availability check before booking.
- Instant booking confirmation after availability check and customer consent.
- Indicative price calculation using owner-configured daily rates.
- Online and offline payment options (online payment requires a verified payment provider).
- Central MongoDB catalogue and booking records.
- Owner email notification adapter (SMTP credentials required).
- Planned Telegram, Instagram and website channel adapters.

## Categories
1. Bikes
2. Cars
3. Scooters
4. Commercial Vehicles
5. Other Rental Items

Categories are data-driven, so the owner can add new categories without changing the assistant prompt.

## Architecture
```text
Telegram / Instagram / Website
            |
       Channel adapters
            |
     RentVerse API (FastAPI)
            |
    AI assistant / LangGraph
            |
   Search + availability + booking
            |
         MongoDB
            |
     Owner email notification
            |
      Payment gateway
```

## Repository learning path
| Folder | Topic |
|---|---|
| Day-1 | Reference-style notebook and first multilingual assistant |
| Day-2 | Intent classification and structured rental enquiry |
| Day-3 | Customer support and conversation memory |
| Day-4 | MongoDB catalogue, availability, quotes and booking API |
| Day-5 | Rental policy PDF retrieval (RAG) |
| Day-6 | LangGraph specialist routing |
| app/ | Reusable FastAPI and MongoDB backend |
| tests/ | Core business-rule tests |
| docs/ | Booking and integration guides |

## Quick start
1. Install Python 3.10+ and MongoDB Community or use MongoDB Atlas.
2. Create and activate a virtual environment.
3. Run `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and configure `MONGODB_URI`.
5. Start the API with `uvicorn app.main:app --reload`.
6. Open `http://127.0.0.1:8000/docs`.
7. Run tests with `pytest -q`.

## Booking lifecycle
The API checks availability, validates customer consent, and immediately creates a `CONFIRMED` booking when the requested quantity is available. Payment remains `UNPAID` until the payment provider verifies it. The owner receives an email only when SMTP is configured.

**Production note:** simultaneous requests for the same remaining unit need an atomic inventory hold or MongoDB transaction to prevent race conditions. Owner/admin authentication, cancellation/refund flows and provider callbacks must be added before public launch.

## Integrations and security
Telegram, Instagram, website deployment, email delivery and online payment require real credentials, HTTPS webhooks and provider-side configuration. They are not live merely because environment variable placeholders exist. Never commit secrets or collect OTPs, PINs, CVVs, passwords or full card details in chat.
