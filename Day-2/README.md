# Day 2 — Rental Intent Classification and Data Extraction

## Objective
Convert a natural-language message into structured rental information.

## Supported intents
- `search` — find rental listings
- `availability` — check dates and quantity
- `pricing` — request a quote
- `booking` — reserve an item
- `modification` — change a booking
- `cancellation` — cancel a booking
- `general` — ask a platform question

## Fields to extract
Category, item description, pickup city, pickup date/time, return date/time, quantity, daily budget, preferred language, and missing details.

## Run
Set `GROQ_API_KEY`, install the repository requirements, then run:
`python Day-2/task.py`

Type `exit` to stop. Unknown values must remain empty; the model must not guess dates, rates, or customer details.
