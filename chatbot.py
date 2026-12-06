# CodeAlpha Python Programming Internship - Task 4
# Basic Chatbot

def get_response(user_message):
    message = user_message.lower().strip()

    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye":
        return "Goodbye!"
    elif message == "what is your name":
        print("bot:My name is python Bot")
    elif message == "thank you":
        print("bot:You are wlecome!")
    elif message == "good morning":
        print("bot:Good morning!Have a nice day!")
    else:
        return "Sorry, I don't understand that. Try: hello, how are you, or bye."


def main():
    print("Basic Chatbot")
    print("Type 'hello', 'how are you', or 'bye'.")

    while True:
        user_message = input("You: ")
        print("Bot:", get_response(user_message))

        if user_message.lower().strip() == "bye":
            break


if __name__ == "__main__":
    main()
