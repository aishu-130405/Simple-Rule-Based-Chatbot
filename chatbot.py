
import re

# Predefined chatbot responses
responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Nice to meet you.",
    "how are you": "I am fine. Thank you!",
    "your name": "I am a simple rule-based chatbot.",
    "help": "Sure! Tell me what you need help with.",
    "thank you": "You're welcome!",
    "bye": "Goodbye! Have a nice day!"
}

# Function to clean user input
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text.strip()

# Function to generate chatbot response
def chatbot(user_input):
    text = clean_text(user_input)

    for keyword, response in responses.items():
        if keyword in text:
            return response

    return "Sorry, I don't understand. Can you rephrase?"

# Main program
print("Chatbot: Hello! Welcome to my chatbot.")
print("Chatbot: Type 'bye' to exit.")

while True:
    user = input("You: ")

    reply = chatbot(user)

    print("Chatbot:", reply)

    if clean_text(user) == "bye":
        break
