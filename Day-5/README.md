# Day 5 - Drive Ready OPC

## About
This is my Day 5 task for the Drive Ready OPC initiative.

In this task, I added document search and separate chat memory to AutoMate AI. It can read dealership PDF documents and use the information in them to answer questions.

## What I did
- Connected AutoMate AI to the Groq API.
- Uploaded dealership PDF documents.
- Read the PDF files and split their text into smaller parts.
- Converted the text into embeddings and stored them in Chroma.
- Added a search tool to find information from the uploaded documents.
- Added thread-based memory so different conversations keep their own history.
- Tested the memory using two different conversation IDs.
- Added an interactive chat to ask questions about the documents.

## Requirements
- Google Colab
- Groq API key
- Python
- Dealership-related PDF documents

## How to Run
1. Open the Day 5 code in Google Colab.
2. Add `GROQ_API_KEY` in Colab Secrets.
3. Enable notebook access to the secret.
4. Install the required libraries.
5. Run the cells in order.
6. Upload dealership PDF files when asked.
7. Enter a conversation ID when the chat starts.
8. Ask questions about the uploaded documents.

## Main Parts
- **PDF Reading:** Reads the uploaded dealership PDF files.
- **Document Search:** Finds useful information from the PDFs.
- **Chroma:** Stores the document embeddings for searching.
- **Thread Memory:** Keeps each conversation separate using its conversation ID.

## Important Notes
- Upload only dealership documents that you are allowed to use.
- Do not upload customer IDs, bank statements, or other private records.
- The assistant answers document-related questions using the uploaded PDFs. If the information is not found, it should say so instead of guessing.
- The chat memory is stored in the current Colab session and is for learning and testing.

## Tools Used
- Python
- Google Colab
- Groq API
- LangChain
- Chroma
- Hugging Face Embeddings
- PyPDF
