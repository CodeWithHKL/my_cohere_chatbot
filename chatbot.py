import warnings
warnings.filterwarnings("ignore", category=UserWarning)

from dotenv import load_dotenv
import os
import cohere

# Load API key
load_dotenv()
co = cohere.Client(os.getenv("COHERE_API_KEY"))

# Simple chat loop w/ history
chat_history = ""

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        print("Exiting chat. Goodbye!")
        break

    # Add user to history
    prompt = f"{chat_history}\nUser: {user_input}\nAI:"

    # Call Cohere Chat API
    response = co.chat(
        model="command-xlarge-nightly",
        message=prompt,
        max_tokens=150,
        temperature=0.7
    )

    # Get the reply text
    reply = response.text
    print("AI:", reply)

    # Update chat history
    chat_history += f"\nUser: {user_input}\nAI: {reply}"
