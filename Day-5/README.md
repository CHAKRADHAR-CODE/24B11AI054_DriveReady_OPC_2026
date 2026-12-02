# Day 5 — Rental Policy Knowledge Base (RAG)

**Goal:** let RentVerse answer policy questions using owner-approved documents rather than guessing.

## Documents to index
Rental terms, deposit rules, cancellation/refund conditions, pickup/return instructions, late-return rules, damage reporting, and category-specific conditions.

## Pipeline
PDF Loader → Text Splitter → Hugging Face Embeddings → Chroma Vector Store → Relevant Chunks → Grounded Answer with Source/Page.

## Run
1. Create a `rental_policies/` folder in the repository root.
2. Add only public or owner-approved rental policy PDFs. Do not add customer identity or payment documents.
3. Install the project's requirements.
4. Run `python Day-5/task.py`.
5. Ask a question and inspect the retrieved filename and page details.

The script refuses to run when the folder has no PDF. This starter exercise displays supporting passages; it does not make up policies or create bookings.
