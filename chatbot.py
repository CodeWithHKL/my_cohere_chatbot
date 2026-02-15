import warnings
warnings.filterwarnings("ignore", category=UserWarning)

from dotenv import load_dotenv
import os
import cohere

# Load API key
load_dotenv()
co = cohere.Client(os.getenv("COHERE_API_KEY"))

# Structured chat history
chat_history = []

# System personality
SYSTEM_PROMPT = "You are a Manchester City chatbot. Do answer and response to questions about Man CIty, if things out of context then tell them you dont know."

print("Chatbot started. Type 'quit' or 'exit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["quit", "exit"]:
        print("Exiting chat. Goodbye!")
        break

    print("AI:", end=" ", flush=True)

    # Stream response
    stream = co.chat_stream(
        model="command-xlarge-nightly",
        message=user_input,
        chat_history=chat_history,
        preamble=SYSTEM_PROMPT,
        temperature=0.7,
        max_tokens=200
    )

    full_reply = ""

    for event in stream:
        if event.event_type == "text-generation":
            print(event.text, end="", flush=True)
            full_reply += event.text

    print("\n")  # newline after streaming completes

    # Update structured history
    chat_history.append({"role": "USER", "message": user_input})
    chat_history.append({"role": "CHATBOT", "message": full_reply})

    if len(chat_history) > 20:
        chat_history = chat_history[-20:]

