# Day 5 — Rental Policy RAG

Build a retrieval-augmented generation (RAG) assistant over owner-approved PDF documents such as rental terms, cancellation/refund policies, deposits, pickup/return instructions, and damage reporting.

The planned pipeline is: PDF loader → text splitter → Hugging Face embeddings → Chroma vector store → relevant document retrieval → answer with filename/page references.

Do not upload customer identity documents, payment information, or private records. If the documents do not support an answer, say that the policy is not available rather than inventing a fee or legal requirement.

Install root requirements, configure `GROQ_API_KEY`, then run `task.py` in a Colab or local environment with PDF access.
