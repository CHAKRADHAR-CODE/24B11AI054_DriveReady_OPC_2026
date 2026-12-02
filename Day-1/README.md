# Day 1 — RentVerse AI: Multilingual Rental Assistant

**Goal:** build the first conversational assistant for RentVerse, an AI-powered multi-category rental platform.

## What the platform rents
Bikes, cars, scooters, commercial vehicles, and other rental items. The assistant should understand Telugu, English, and Hindi and help customers explain what they need.

## What you learn today
- Connect to Groq using LangChain.
- Write a clear system prompt for RentVerse.
- Match the customer's language.
- Keep short-term conversation history.
- Protect API keys using Google Colab Secrets.

## Run
1. Open `task.ipynb` in Google Colab.
2. Add `GROQ_API_KEY` in Colab Secrets and enable notebook access.
3. Run every cell from top to bottom.
4. Ask for a rental item in English, Telugu, and Hindi.

**Scope:** Day 1 is only a conversational prototype. It does not access live inventory, confirm availability, create bookings, process payments, send email, or connect Telegram/Instagram/web channels. Do not invent a price or claim that a booking is confirmed.

## Files
- `task.ipynb` — step-by-step Google Colab notebook.
- `task.py` — same exercise as a local Python script.
