# Simple Chatbot 🤖

print("👋 Hello! I am your friendly chatbot.")
print("Type 'exit' to end the chat.\n")

responses = {
    "hi": "Hello! How are you?",
    "hello": "Hi there! How can I help you?",
    "how are you": "I'm just a program, but I'm doing great! 😄",
    "what is your name": "I am ChatPy, your simple chatbot.",
    "bye": "Goodbye! Have a nice day! 👋"
}

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Chatbot: Bye! 👋")
