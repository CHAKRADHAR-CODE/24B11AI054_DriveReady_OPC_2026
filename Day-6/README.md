# Day 6 - Drive Ready OPC

## About
This is my Day 6 task for the Drive Ready OPC initiative.

In this task, I improved MotoMate AI by using LangGraph to send customer messages to the correct specialist. It has separate routes for vehicle inventory, dealership FAQs, and general two-wheeler questions.

## What I did
- Created a message classifier to identify the customer's request.
- Added an inventory specialist to search the dealership CSV file.
- Added an FAQ specialist to answer dealership policy questions.
- Added a general assistant for greetings and two-wheeler questions.
- Used LangGraph to connect the classifier and specialist nodes.
- Added a chat function and an interactive chat option.

## Files
- `task(5).py` - Main Python code for the Day 6 task.
- `inventory_template.csv` - CSV template for dealership vehicle details.
- `test(3).csv` - Sample messages and expected behaviour for testing.
- `README.md` - Project information and run instructions.

## Requirements
- Python
- Google Colab or a Python environment
- Groq API key
- Required Python libraries: `langchain-groq`, `langgraph`, and `pydantic`

## How to Run
1. Keep `task(5).py` and `inventory_template.csv` in the same folder.
2. Add your Groq API key as `GROQ_API_KEY` in your environment or Colab Secrets.
3. Install the required Python libraries.
4. Run `task(5).py`.
5. Type a question when the chat starts.
6. Type `exit`, `quit`, or `bye` to stop the chat.

## How It Works
1. The classifier identifies the message as `inventory`, `faq`, or `other`.
2. LangGraph sends it to the matching specialist node.
3. The specialist prepares a reply and returns the result.

## Inventory CSV
Add dealership vehicle records to `inventory_template.csv` using its existing column headings. The assistant searches only vehicles whose status is `AVAILABLE`. It can filter by budget, fuel type, transmission, category, and vehicle details.

The uploaded CSV is only a blank template. Add current vehicle records before expecting inventory search results.

## Important Notes
- Inventory answers are based on the CSV file, not live dealership systems.
- Confirm vehicle availability with dealership staff before visiting.
- FAQ answers use only the approved facts included in the Python code.
- The assistant should not invent prices, stock details, warranty promises, or legal requirements.
- Keep your Groq API key private. Do not upload it to GitHub.

## Tools Used
- Python
- Groq API
- LangChain
- LangGraph
- Pydantic
- CSV
