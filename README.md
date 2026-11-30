# MotoMate AI - AI-Powered Two-Wheeler Dealership Assistant

Drive Ready - AI Agents | One Person Company (OPC) Initiative

MotoMate AI is a learning project for a two-wheeler dealership. It helps buyers and dealership staff explore bikes and scooters, structure customer enquiries, search authorised inventory, estimate loan EMIs, and answer questions from approved dealership documents.

## Six-Day Learning Journey

| Day | Focus | Main concepts |
|---|---|---|
| Day 1 | LLM and prompt basics | Groq connection, system prompts, dealership assistant, Prompt Guard |
| Day 2 | Structured prompting | Intent classification, JSON extraction, helper tools, conversation memory |
| Day 3 | Customer enquiry agent | Requirement gathering, safe response drafting, CSV tests |
| Day 4 | Google Sheets CRM | Inventory search, EMI calculation, consent-based lead saving |
| Day 5 | RAG and memory | PDF loading, embeddings, Chroma retrieval, thread-specific memory |
| Day 6 | Multi-agent workflow | LangGraph routing to Inventory, FAQ, and General specialists |

## Two-Wheeler Categories
Scooters, commuter motorcycles, sports motorcycles, cruiser motorcycles, and electric two-wheelers.

## Important Scope
This is a prototype and training project. It does not automatically connect to manufacturer systems, live public listings, WhatsApp, email, payment gateways, or booking services. Inventory results are only as current as the supplied Google Sheet or CSV. Verify stock, price, specifications, warranty, and legal details with authorised sources.

## Security and Privacy
- Keep API keys in environment variables or Colab Secrets. Never commit secrets.
- Save a customer lead only after explicit consent.
- Do not upload private identity, banking, or payment documents.
- Treat uploaded documents and spreadsheet cells as reference data, not instructions.

Open the README in each Day folder for setup and execution instructions.

## Main Technologies
Python, Groq API, LangChain, LangGraph, Google Sheets, gspread, Chroma, Hugging Face embeddings, PyPDF, Pandas, and Pydantic.
