import random
from datetime import datetime


# ---------------------------------------------------------
# Predefined responses for each category of user input
# ---------------------------------------------------------
GREETING_RESPONSES = ["Hi!", "Hello there!", "Hey! Good to see you."]
WELLBEING_RESPONSES = ["I'm fine, thanks!", "I'm doing great, how about you?", "All good here!"]
FAREWELL_RESPONSES = ["Goodbye!", "Bye! Take care.", "See you soon!"]
THANKS_RESPONSES = ["You're welcome!", "No problem at all!", "Anytime!"]
NAME_RESPONSES = ["I'm a simple rule-based chatbot.", "You can call me PyBot."]
UNKNOWN_RESPONSES = [
    "Sorry, I didn't understand that. Can you rephrase?",
    "I'm not sure what you mean. Could you try again?",
    "Hmm, that's beyond what I know right now."
]

# Keywords mapped to which category they belong to
GREETING_KEYWORDS = ["hello", "hi", "hey", "good morning", "good evening"]
WELLBEING_KEYWORDS = ["how are you", "how're you", "how are u"]
FAREWELL_KEYWORDS = ["bye", "goodbye", "see you", "exit", "quit"]
THANKS_KEYWORDS = ["thanks", "thank you", "thx"]
NAME_KEYWORDS = ["your name", "who are you"]
HELP_KEYWORDS = ["help", "what can you do"]
TIME_KEYWORDS = ["time", "what time is it"]
DATE_KEYWORDS = ["date", "today's date", "what day is it"]
JOKE_KEYWORDS = ["joke", "make me laugh", "funny"]

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the function break up with the loop? It felt used.",
    "I told my computer I needed a break, and it said: 'No problem, I'll go to sleep.'"
]


# ---------------------------------------------------------
# Helper functions
# ---------------------------------------------------------
def contains_any(text, keywords):
    """Return True if any keyword from the list appears in the text."""
    return any(keyword in text for keyword in keywords)


def get_current_time():
    """Return the current time as a formatted string."""
    return datetime.now().strftime("%I:%M %p")


def get_current_date():
    """Return today's date as a formatted string."""
    return datetime.now().strftime("%A, %B %d, %Y")


def get_help_message():
    """Return a message describing what the chatbot can do."""
    return (
        "I can respond to greetings, tell you how I'm doing, share the time "
        "or date, tell a joke, and say goodbye. Try saying 'hello', "
        "'how are you', 'tell me a joke', or 'bye'."
    )


# ---------------------------------------------------------
# Core response logic
# ---------------------------------------------------------
def get_response(user_input):
    """Determine and return an appropriate chatbot response."""
    text = user_input.lower().strip()

    if text == "":
        return "Please type something so I can respond."

    elif contains_any(text, FAREWELL_KEYWORDS):
        return random.choice(FAREWELL_RESPONSES)

    elif contains_any(text, GREETING_KEYWORDS):
        return random.choice(GREETING_RESPONSES)

    elif contains_any(text, WELLBEING_KEYWORDS):
        return random.choice(WELLBEING_RESPONSES)

    elif contains_any(text, THANKS_KEYWORDS):
        return random.choice(THANKS_RESPONSES)

    elif contains_any(text, NAME_KEYWORDS):
        return random.choice(NAME_RESPONSES)

    elif contains_any(text, HELP_KEYWORDS):
        return get_help_message()

    elif contains_any(text, TIME_KEYWORDS):
        return "The current time is " + get_current_time() + "."

    elif contains_any(text, DATE_KEYWORDS):
        return "Today's date is " + get_current_date() + "."

    elif contains_any(text, JOKE_KEYWORDS):
        return random.choice(JOKES)

    else:
        return random.choice(UNKNOWN_RESPONSES)


def is_farewell(user_input):
    """Check if the user's input signals they want to end the chat."""
    return contains_any(user_input.lower().strip(), FAREWELL_KEYWORDS)


# ---------------------------------------------------------
# Main chatbot loop
# ---------------------------------------------------------
def chatbot():
    print("=" * 50)
    print("Chatbot: Hello! I'm a simple rule-based chatbot.")
    print("Chatbot: Type 'help' to see what I can do, or 'bye' to exit.")
    print("=" * 50, "\n")

    conversation_count = 0

    while True:
        user_input = input("You: ")
        conversation_count += 1

        response = get_response(user_input)
        print("Chatbot:", response, "\n")

        if is_farewell(user_input):
            break

    print("=" * 50)
    print(f"Chatbot: We exchanged {conversation_count} messages. See you next time!")
    print("=" * 50)


if __name__ == "__main__":
    chatbot()
