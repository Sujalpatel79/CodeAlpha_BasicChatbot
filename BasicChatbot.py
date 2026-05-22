def get_response(user_input):
    """Return a predefined reply based on the user's input."""
    msg = user_input.lower().strip()

    if msg in ["hello", "hi", "hey"]:
        return "Hi there! 👋 How can I help you?"
    elif msg in ["how are you", "how are you?"]:
        return "I'm fine, thanks! 😊 How about you?"
    elif msg in ["what is your name", "who are you"]:
        return "I'm SimpleBot — a rule-based chatbot!"
    elif msg in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a great day! 👋"
    elif msg in ["help", "what can you do"]:
        return "Try saying: hello · how are you · tell me a joke · bye"
    elif "joke" in msg:
        return "Why do programmers prefer dark mode? Because light attracts bugs! 🐛"
    elif "thank" in msg:
        return "You're welcome! 😊"
    else:
        return "Hmm, I didn't understand that. Type 'help' to see what I can do."


def chat():
    """Main loop — keeps the conversation going until the user says bye."""
    print("=" * 40)
    print("  SimpleBot — Rule-Based Chatbot")
    print("=" * 40)
    print("SimpleBot: Hello! I'm SimpleBot. Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")

        if not user_input.strip():   # skip empty input
            continue

        response = get_response(user_input)
        print(f"SimpleBot: {response}\n")

        if user_input.lower().strip() in ["bye", "goodbye", "see you"]:
            break


# ── Entry point ──────────────────────────────────────────────
if __name__ == "__main__":
    chat()