# Day 6 — LangGraph Multi-Agent Workflow

Day 6 defines the planned orchestration of four focused specialists:

1. **Rental Search Agent** — category, city, budget, date and catalogue search.
2. **Booking Agent** — collects details, checks availability, requests consent and creates a pending request.
3. **Policy FAQ Agent** — retrieves owner-approved policy documents from the Day-5 RAG index.
4. **General Support Agent** — answers platform questions in Telugu, English and Hindi.

The graph should classify intent, route to one specialist, and return a grounded response. Human/owner approval is required before a pending request becomes confirmed. A payment gateway callback must be verified before payment status changes.

This day is an orchestration learning exercise. The production graph, Telegram/Instagram adapters, website frontend, payment gateway and deployment still require configuration and end-to-end testing.
