import re
import random

# Define patterns and responses
pairs = [
    [
        r"Hello",
        ["Hello! How are you feeling today?", "Hi there! What’s on your mind?"]
    ],
    [
        r"My name is (.*)",
        ["Hello %1, how can I help you today?"]
    ],
    [
        r"I feel (.*)",
        ["Why do you feel %1?", "What makes you feel %1?"]
    ],
    [
        r"I am (.*)",
        ["How long have you been %1?", "Why are you %1?"]
    ],
    [
        r"Because (.*)",
        ["Is that the real reason?", "What other reasons might there be?"]
    ],
    [
        r"My mother is (.*)",
        ["Tell me more about your mother."]
    ],
    [
        r"I need (.*)",
        ["Why do you need %1?", "Would it really help you to get %1?"]
    ]
]

def respond(user_input):
    for pattern, responses in pairs:
        match = re.match(pattern, user_input, re.IGNORECASE)
        if match:
            response = random.choice(responses)
            for i in range(1, len(match.groups()) + 1):
                response = response.replace(f"%{i}", match.group(i))
            return response
    return "Tell me more about that."

def chat():
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("ELIZA: Goodbye!")
            break
        print("ELIZA:", respond(user_input))

if __name__ == "__main__":
    chat()