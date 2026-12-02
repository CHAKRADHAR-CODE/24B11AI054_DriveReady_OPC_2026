# Day 5 — Rental Policy Knowledge Base (RAG)

## Objective
Answer RentVerse policy questions using owner-approved documents.

Index rental terms, deposits, cancellation/refund rules, pickup/return instructions, late-return rules, damage reporting, and category-specific conditions.

## Pipeline
PDF Loader → Text Splitter → Hugging Face Embeddings → Chroma → Retrieved passages → Answer with source and page.

## Run
1. Create `rental_policies/` in the repository root.
2. Add only owner-approved policy PDFs. Never add customer identity or payment documents.
3. Install repository requirements.
4. Run `python Day-5/task.py`.

If no PDF is present, the script stops. Never invent a fee, deposit rule, or refund promise. RAG cannot check availability or create bookings.
