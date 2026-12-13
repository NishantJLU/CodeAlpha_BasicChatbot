# Function that chooses a chatbot reply using if, elif, and else
def get_response(message):
    # Clean the input by removing outer spaces and converting to lowercase
    cleaned_message = message.strip().lower()

    if cleaned_message == "hello":
        return "Hi!"
    elif cleaned_message == "how are you":
        return "I'm fine, thanks!"
    elif cleaned_message == "bye":
        return "Goodbye!"
    else:
        return "I didn't understand that. Try 'hello', 'how are you', or 'bye'."


def main():
    print("Simple Chatbot (type 'bye' to quit)")

    # Keep the conversation going until the user decides to exit
    while True:
        user_input = input("You: ")
        reply = get_response(user_input)
        print("Chatbot:", reply)

        # Exit condition: stop the loop once the user enters "bye"
        if user_input.strip().lower() == "bye":
            break


if __name__ == "__main__":
    main()
