# Day 4 - Drive Ready OPC

## About
This is my Day 4 task for the Drive Ready OPC initiative.

In this task, I connected AutoMate AI to Google Sheets. The assistant can search the dealership's vehicle inventory, calculate an estimated loan EMI, and save customer enquiries as leads.

## What I did
- Connected Google Sheets with Python.
- Created an Inventory sheet to store vehicle details.
- Created a Leads sheet to store customer enquiries.
- Added a tool to search available vehicles.
- Added a tool to calculate monthly loan EMI.
- Added a tool to save a customer lead after getting permission.
- Added a chat feature to interact with AutoMate AI.

## Requirements
- Google Colab
- Groq API key
- Google account
- Access to Google Sheets

## How to Run
1. Open the code in Google Colab.
2. Add `GROQ_API_KEY` in Colab Secrets and enable notebook access.
3. Run the code.
4. Allow Google account access when asked.
5. The code will create or open a Google Sheet named `AutoMate AI - Dealership CRM`.
6. Add dealership vehicle details in the `Inventory` sheet.
7. Start chatting with AutoMate AI.

## Google Sheet
The spreadsheet has two tabs:
- `Inventory` - Stores vehicle details such as model, price, fuel type, transmission and availability.
- `Leads` - Stores customer enquiries after the customer gives permission.

## Important Notes
- Only vehicles marked `AVAILABLE` in the Inventory sheet will appear in search results.
- The EMI is only an estimate. Check the final loan details with the lender.
- A customer enquiry is saved only after the customer agrees.
- This project does not send WhatsApp messages, emails, or bookings.

## Tools Used
- Python
- Google Colab
- Google Sheets
- Groq API
- LangChain
- gspread
