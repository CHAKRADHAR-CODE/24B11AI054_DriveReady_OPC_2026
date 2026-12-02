# Day 6 — LangGraph Multi-Agent Rental Assistant

## Objective
Route each customer message to the correct RentVerse specialist.

- Rental Search: category, city, dates, budget, item preferences.
- Booking: gather missing details, check inventory, show quote, obtain consent, request instant confirmation from booking service.
- Policy FAQ: retrieve Day-5 approved policy passages.
- General Support: answer platform questions in Telugu, English, and Hindi.

## Flow
Customer message → Intent classifier → Conditional router → Specialist → Response.

## Run
Set `GROQ_API_KEY`, install requirements, and run `python Day-6/task.py`.

This is an agent-routing exercise, not a live booking integration. Never claim availability or booking success from the mock flow. Real confirmation requires a live availability recheck and explicit customer consent; payment remains UNPAID until verified.
