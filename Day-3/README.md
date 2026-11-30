# Day 3 - Drive Ready OPC

## About
This is my Day 3 task for the Drive Ready OPC initiative.

I worked on MotoMate AI, a basic assistant for used-bike dealerships. It can understand customer enquiries, remember recent chat messages, and help prepare replies for customers.

## What I did
- Set up MotoMate AI using a language model.
- Added a conversation memory feature.
- Tested whether the assistant can remember details shared earlier.
- Added a CSV file with sample questions.
- Ran the test questions and checked the results.
- Added a simple chat where users can ask questions, reset the conversation, or exit.

## Files
- `task(2).py` - Day 3 Python code.
- `test.csv` - Sample questions used to test the assistant.
- `README.md` - Instructions about this task.

## Requirements
- Google Colab
- Python
- Google API key or OpenAI API key
- Required Python libraries

## How to Run
1. Open the Python code in Google Colab.
2. Choose the model provider in the code: `google` or `openai`.
3. Add the matching API key in Colab Secrets:
   - For Google, use `GOOGLE_API_KEY`.
   - For OpenAI, use `OPENAI_API_KEY`.
4. Enable notebook access to the secret.
5. Install the required libraries.
6. Run the code cells in order.
7. When asked, upload the `test.csv` file.
8. Check the test results and try asking your own questions.

## Note
This assistant is only a basic demo. It is not connected to a real dealership inventory, Google Sheets, CRM, or messaging app. It cannot confirm live vehicle availability, prices, or send messages.

## Tools Used
- Python
- Google Colab
- LangChain
- Google Gemini or OpenAI
- Pandas
