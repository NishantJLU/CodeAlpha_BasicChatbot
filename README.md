# Basic Chatbot

A simple rule-based terminal chatbot built for **CodeAlpha Python Internship — Task 4**.

## Requirements

- Python 3 (uses only the Python standard library)

## Run

```bash
python3 chatbot.py
```

## Sample Conversation

```text
Simple Chatbot (type 'bye' to quit)
You: hello
Chatbot: Hi!
You: how are you
Chatbot: I'm fine, thanks!
You: what is your name?
Chatbot: I didn't understand that. Try 'hello', 'how are you', or 'bye'.
You: bye
Chatbot: Goodbye!
```

## How It Works

- **Response function (`get_response`)**: Cleans the user's message with `.strip().lower()` so extra spaces and letter casing do not affect matching.
- **Conditional branching (`if`/`elif`/`else`)**: Matches `"hello"`, `"how are you"`, and `"bye"` to their exact replies, and falls back to a help message for any unrecognized input.
- **Conversation loop (`while True`)**: Repeatedly reads input via `input()`, passes it to `get_response()`, prints the reply, and exits with `break` once the cleaned input is `"bye"`.

## Author

Nishant Singh
