# Day 1 — RentVerse: Multilingual Rental Assistant

## Objective
Create the first AI assistant for RentVerse, a platform that rents **bikes, cars, scooters, commercial vehicles, and other rental items**.

## What you will learn
- Connect a language model using LangChain and Groq.
- Write a system prompt for a rental assistant.
- Respond in Telugu, English, or Hindi.
- Keep short-term conversation memory.
- Store API keys safely using Colab Secrets.

## Run the notebook
1. Open `task.ipynb` in Google Colab.
2. Add `GROQ_API_KEY` under Colab Secrets and allow notebook access.
3. Run all cells in order.
4. Test with messages in Telugu, English, and Hindi.

## Example
Customer: "I need a scooter in Rajahmundry for two days."
Assistant: asks for any missing pickup/return time and budget details.

**Important:** this is a conversation-only prototype. It is not connected to real inventory, live prices, availability, bookings, payments, Telegram, Instagram, website, or email. It must not invent stock or claim a booking is confirmed.
