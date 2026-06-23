

import random

print("🤖 Simple Chatbot (type 'bye' to exit)")
print("--------------------------------------")


greetings = ["hi", "hello", "hey"]
greet_responses = ["Hello!", "Hi there!", "Hey! How can I help you?"]

while True:
    user = input("You: ").lower()

    
    if user in greetings:
        print("Bot:", random.choice(greet_responses))

    
    elif "your name" in user:
        print("Bot: I am a simple rule-based chatbot.")

    
    elif "how are you" in user:
        print("Bot: I am doing great! What about you?")

    
    elif "python" in user:
        print("Bot: Python is a popular programming language.")

    
    elif "joke" in user:
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the computer get cold? Because it forgot to close Windows!",
            "Why do Java developers wear glasses? Because they don't C#!"
        ]
        print("Bot:", random.choice(jokes))

    
    elif "time" in user:
        from datetime import datetime
        now = datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", now)

    
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day 😊")
        break

    
    else:
        print("Bot: Sorry, I didn't understand that. Try something else!")