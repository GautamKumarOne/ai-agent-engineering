from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration from the .env file
load_dotenv()

# Create a client that communicates with Ollama
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("My AI Assistant")
print("=" * 40)

messages = []

while True :
    user_input = input("\nYou : ")

    messages.append(
        {
            "role" :"user",
            "content": user_input
        }
    )

    if user_input.lower() == "quit":
        print("\nAI  : Goodbye! Have a great day.")
        break

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )
    messages.append(
        {
            "role" :"asistant",
            "content": response.choices[0].message.content
        }
    )

    # Display the response
    print(response.choices[0].message.content)
