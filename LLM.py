from transformers import pipeline

# Use a lightweight instruction model
chatbot = pipeline("text-generation", model="distilgpt2")

def get_llm_response(prompt):
    response = chatbot(prompt, max_length=50, num_return_sequences=1)
    return response[0]['generated_text']

if __name__ == "__main__":
    print("LLM Chatbot (Lightweight)")
    print("Type 'quit' to stop.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        reply = get_llm_response(user_input)
        print("LLM:", reply)