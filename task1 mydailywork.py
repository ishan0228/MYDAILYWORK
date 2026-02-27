def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    # Greeting
    if user_input in ["hi", "hello", "hey"]:
        return "Hello! How can I help you today?"

    # Asking about the bot
    elif "your name" in user_input:
        return "I am a simple rule-based chatbot."

    # Asking how the bot is
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking."

    # Help request
    elif "help" in user_input:
        return "Sure! You can ask me about my name or say hello."

    # Exit conversation
    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a nice day 😊"

    # Default response
    else:
        return "Sorry, I don't understand that. Can you rephrase?"


# Main chat loop
print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_message = input("You: ")
    response = chatbot_response(user_message)
    print("Chatbot:", response)

    if user_message.lower() in ["bye", "exit", "quit"]:
        break