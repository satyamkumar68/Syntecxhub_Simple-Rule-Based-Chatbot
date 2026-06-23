import re
import datetime
import csv
import os

# Knowledge base for Coffee Shop FAQs
KNOWLEDGE_BASE = {
    r"\b(time|open|close|hours)\b": "We are open from 7 AM to 8 PM every day.",
    r"\b(wifi|internet)\b": "Yes, we offer free Wi-Fi to all our customers. The password is 'coffee2026'.",
    r"\b(location|located|where)\b": "We are located at 123 Main St, downtown.",
    r"\b(food|eat|menu)\b": "We sell a variety of pastries, sandwiches, and salads.",
    r"\b(vegan|dairy-free|dairy free)\b": "Yes, we have almond and oat milk, as well as vegan pastries.",
    r"\b(best seller|popular|recommend)\b": "Our caramel macchiato and avocado toast are our best sellers!"
}

# Intents dictionary
INTENTS = {
    "greeting": r"\b(hi|hello|hey|greetings|howdy)\b",
    "help": r"\b(help|how can you help|what can you do|support)\b",
    "how_are_you": r"\b(how are you|how's it going|what's up)\b",
    "name": r"\b(what is your name|who are you|what's your name)\b",
    "bye": r"\b(bye|goodbye|see you|cya)\b"
}

def log_conversation(user_input: str, bot_response: str, log_file: str = "chat_log.csv"):
    """Logs the conversation to a CSV file including timestamp, user input, and bot response."""
    file_exists = os.path.isfile(log_file)
    with open(log_file, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "User Input", "Bot Response"])
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow([timestamp, user_input, bot_response])

def detect_intent(user_input: str) -> str:
    """Detects the intent of the user input using regex-based pattern matching."""
    user_input = user_input.lower()
    for intent, pattern in INTENTS.items():
        if re.search(pattern, user_input):
            return intent
    return "fallback"

def get_kb_answer(user_input: str) -> str:
    """Matches user query against the Knowledge Base."""
    user_input = user_input.lower()
    for pattern, answer in KNOWLEDGE_BASE.items():
        if re.search(pattern, user_input):
            return answer
    return None

def generate_response(user_input: str) -> str:
    """Generates a response based on knowledge base match or detected intent."""
    # First, try to answer from the knowledge base
    kb_answer = get_kb_answer(user_input)
    if kb_answer:
        return kb_answer
    
    # If no KB match, handle conversational intents
    intent = detect_intent(user_input)
    
    if intent == "greeting":
        return "Hello! Welcome to the Coffee Shop Chatbot. How can I help you today?"
    elif intent == "help":
        return "I can answer questions about our coffee shop (hours, location, menu, wifi). Just ask!"
    elif intent == "how_are_you":
        return "I'm just a bot, but I'm doing great! How can I assist you?"
    elif intent == "name":
        return "I'm the Coffee Shop Assistant."
    elif intent == "bye":
        return "Goodbye! Have a great day!"
    else:
        # Fallback response
        return "I'm not sure I understand. Could you rephrase that? You can ask for 'help' to see what I can do."

def main():
    """Main CLI loop for the chatbot."""
    print("Coffee Shop Chatbot initialized.")
    print("Type 'exit' or 'quit' to stop.")
    print("-" * 40)
    
    while True:
        try:
            user_input = input("You: ")
            
            # Check for exit commands explicitly first
            if user_input.lower().strip() in ['exit', 'quit']:
                print("Bot: Goodbye!")
                break
                
            if not user_input.strip():
                continue
                
            # Process input and get response
            response = generate_response(user_input)
            print(f"Bot: {response}")
            
            # Log the turn
            log_conversation(user_input, response)
            
            # Exit if the user said bye
            if detect_intent(user_input) == "bye":
                break
                
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Goodbye!")
            break

if __name__ == "__main__":
    main()
