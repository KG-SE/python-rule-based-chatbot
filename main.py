
import time
import datetime


def display_greeting():
    hour = datetime.datetime.now().hour

    if 6 <= hour < 12:
        print("Good morning!")
    elif 12 <= hour < 17:
        print("Good afternoon!")
    elif 17 <= hour < 21:
        print("Good evening!")
    else:
        print("Good night!")


responses = {
    "hello": "Hello! How can I assist you today?",
    "hi": "Hi there! What would you like to talk about?",
    "how are you": "I'm doing great! Thanks for asking. How can I help you?",
    "who are you": "I'm your personal study buddy, created by Kashan Ghori.",
    "motivate me": "Keep learning and never give up! Every bug you fix makes you a better programmer.",
    "help": "Sure! I'm here to help. You can ask me about greetings, motivation, or the current time.",
}


def get_response(user_input):
    user_input = user_input.lower().strip()

    if user_input == "time":
        current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
        return f"The current time is {current_time}."

    for key, response in responses.items():
        if key in user_input.split() or user_input == key:
            return response

    return "I'm not sure how to respond to that yet. Try asking me something else!"


def run_chatbot():
    display_greeting()

    print("\nHello! I'm Kashan Ghori's Study Buddy.")
    print("You can chat with me or type 'bye' to exit anytime.")

    while True:
        user = input("\nYou: ").strip()

        if not user:
            print("Bot: Please enter a message.")
            continue

        if user.lower() in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Take care and keep learning!")
            break

        reply = get_response(user)

        time.sleep(0.5)
        print(f"Bot: {reply}")


run_chatbot()
