# RentVerse — AI-Powered Multi-Category Rental Platform

RentVerse is a multilingual rental platform concept for discovering and booking **bikes, cars, scooters, commercial vehicles, and other rental items**. Customers can use a website or supported chat channels and receive help in Telugu, English, or Hindi.

> **Project status:** this repository is a student-friendly prototype and implementation roadmap. The core API and MongoDB booking logic are being built here. Telegram, Instagram, production website hosting, email delivery, and payment gateway access require real credentials, webhook URLs, deployment, and provider-side setup. Do not describe those integrations as live until tested end-to-end.

## Main features

- Owner-managed rental categories and item catalogue.
- Search by category, city, dates, budget, and item attributes.
- Date-overlap availability checks before accepting a booking request.
- Indicative rental quote from the owner-entered daily rate.
- Booking request creation with customer consent.
- Booking lifecycle: `PENDING_OWNER` → `CONFIRMED` or `DECLINED`.
- Online/offline payment preference; online payment is not marked paid until a trusted gateway callback is verified.
- Owner email notification adapter (SMTP configuration required).
- AI assistant foundation for Telugu, English, and Hindi.
- Planned channel adapters for Telegram, Instagram, and the website.

## Rental categories

1. Bikes
2. Cars
3. Scooters
4. Commercial Vehicles
5. Other Rental Items

Categories are data-driven. An owner can add a new category through the API without rewriting the assistant's prompt.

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
   Rental and booking services
            |
         MongoDB
            |
    Owner email notification
            |
   Payment provider (planned)
```

## Repository learning path

| Folder | Learning outcome |
|---|---|
| Day-1 | Reference-style notebook and first multilingual rental assistant |
| Day-2 | Intent classification and structured rental enquiry extraction |
| Day-3 | Customer support, conversation memory, and test cases |
| Day-4 | MongoDB catalogue, availability, quote, and booking-request API |
| Day-5 | Rental policy PDF retrieval (RAG) |
| Day-6 | LangGraph routing and integration plan |
| app/ | Reusable RentVerse backend modules |
| tests/ | Automated tests for date overlap and quote calculations |

## Quick start

### 1. Requirements
- Python 3.10+
- MongoDB Community or MongoDB Atlas
- Groq API key (optional for the basic API; required for LLM features)

### 2. Install

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure environment

Copy `.env.example` to `.env` and set `MONGODB_URI`. Keep secrets out of Git.

### 4. Run API

```bash
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` to explore the API.

### 5. Run tests

```bash
pytest -q
```

## Important booking and payment rules

- A search result is not a reservation.
- A booking request is saved as `PENDING_OWNER`; it is not automatically confirmed.
- Availability must be rechecked immediately before accepting a request.
- Prevent overlapping reservations for the same item or quantity in the same time window.
- Payment status is `UNPAID` until a verified payment-provider webhook confirms payment.
- Never collect card numbers, CVVs, PINs, or OTPs in chat.
- Owner approval, cancellation/refund policy, taxes, deposits, and fees must be configured by the business.

## Environment variables

See `.env.example`. Never commit `.env`, API keys, MongoDB credentials, SMTP passwords, or payment secrets.

## Current limitations

This repository does not include real provider credentials or a deployed public service. Instagram messaging requires an eligible Meta app and permissions; Telegram requires a bot token; owner email needs SMTP or a transactional email provider; online payments need a gateway account and signed webhook verification. These must be configured and tested before the platform can take real bookings or money.
