print("Hello! I am your AI chatbot.")
while True:
    user_input = input("You: ").lower()
    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello!")
    elif user_input == "how are you":
        print("Bot: I am fine, thank you for asking!")
    elif "name" in user_input:
        print("Bot: I am a Rule-Based AI Chatbot.")
    elif user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I don't understand.")