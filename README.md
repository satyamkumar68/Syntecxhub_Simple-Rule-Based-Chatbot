[Python projects](https://github.com/satyamkumar68/satyamkumar68/blob/main/LEARNING.md) &nbsp; / &nbsp; Language processing

# Coffee Shop Chatbot

Ask about opening hours, Wi-Fi or the menu. [The Python script](chatbot.py) matches patterns against a small FAQ and records the conversation locally.


## Features

- **Pattern Matching**: Uses regex-based keyword detection (no machine learning models required).
- **Domain Knowledge Base**: Can answer common Coffee Shop FAQs (e.g., hours of operation, Wi-Fi, location, menu, vegan options).
- **Conversational Intents**: Understands basic small talk such as greetings, asking for help, asking the bot's name, and saying goodbye.
- **Interactive CLI**: Runs entirely in your terminal with a continuous loop.
- **Conversation Logging**: Automatically logs every turn of the conversation (timestamp, your input, and the bot's response) into a CSV file (`chat_log.csv`).

## Prerequisites

- **Python 3.x**
- No external libraries or dependencies are required. The script uses only built-in modules (`re`, `datetime`, `csv`, `os`).

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the directory containing the project:
   ```bash
   cd path/to/chatbot
   ```
3. Run the python script:
   ```bash
   python chatbot.py
   ```

## Example Interaction

```text
Coffee Shop Chatbot initialized.
Type 'exit' or 'quit' to stop.
----------------------------------------
You: hi there
Bot: Hello! Welcome to the Coffee Shop Chatbot. How can I help you today?
You: what time do you open?
Bot: We are open from 7 AM to 8 PM every day.
You: do you have any vegan options?
Bot: Yes, we have almond and oat milk, as well as vegan pastries.
You: exit
Bot: Goodbye!
```

## Project Structure

- `chatbot.py`: The main script containing the bot logic and CLI loop.
- `chat_log.csv`: The log file that is automatically generated when you interact with the bot.

## Core Functions

- `detect_intent()`: Matches user input against conversational intents using regex.
- `get_kb_answer()`: Matches user queries against the Coffee Shop Knowledge Base.
- `generate_response()`: Routes the input to check the KB first, then the intents, and returns a fallback if nothing is found.
- `log_conversation()`: Safely appends the chat history to a CSV file.

