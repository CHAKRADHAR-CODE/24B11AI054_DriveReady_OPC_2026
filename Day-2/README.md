# Day 2 - Drive Ready OPC

## About
This is my Day 2 task for the Drive Ready OPC initiative.

I created a simple two-wheeler assistant called MotoMate AI. It can answer general questions about bikes and help users think through vehicle-related decisions.

## What I did
- Connected the notebook to the Groq API.
- Set up MotoMate AI with basic instructions.
- Added request classification for different bike-related questions.
- Extracted details from a bike enquiry in JSON format.
- Added a few helper functions and a vehicle category guide.
- Added conversation memory so it can remember the last few messages.
- Added options to reset the chat or exit.

## Requirements
- Google Colab
- Python
- Groq API key

## How to Run
1. Open the notebook in Google Colab.
2. Add your `GROQ_API_KEY` in Colab Secrets.
3. Enable notebook access to the secret.
4. Install the required libraries.
5. Run the cells in order.
6. Follow the instructions in the chat.

## Note
This is a basic project. It does not have live bike prices, dealer details, or vehicle availability. Current prices and specifications should be checked from official sources.

## Tools Used
- Python
- Google Colab
- Groq API
- LangChain
