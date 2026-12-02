# Day 6 — LangGraph Multi-Agent Workflow

Day 6 introduces a LangGraph workflow that routes a customer message to the correct RentVerse specialist.

1. **Rental Search Agent** — understands category, city, budget, dates, and rental preferences.
2. **Booking Agent** — collects missing details, checks availability, asks for customer consent, and confirms the booking instantly when inventory is available.
3. **Policy FAQ Agent** — answers from owner-approved policy documents indexed in Day 5.
4. **General Support Agent** — answers platform questions in Telugu, English, and Hindi.

The graph in `task.py` is a learning scaffold for intent classification and routing. It does not yet call the Day-4 MongoDB functions, create bookings, send owner emails, or connect Telegram, Instagram, or a website.

For the final booking flow, recheck availability before creating the booking and set the booking status to `CONFIRMED` immediately after customer consent. Payment remains `UNPAID` until verified. Do not require owner approval for the instant-confirmation flow.
