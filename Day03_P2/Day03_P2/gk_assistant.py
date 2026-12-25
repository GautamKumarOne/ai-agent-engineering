from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("      My AI Assistant")
print("=" * 40)

roles = {
    "1" : "You are an AI teacher and you explain in simple language and also encourage user to learn more",
    "2" : "You are a Python expert and you respond in less than 100 words",
    "3" : "You are a travel guide and you provide details about the main question and also provide two additional recommendartions similar to the ask",
    "4" : "You are a Lawyer and you add a disclaimer to seek professional advice"
}

print("1 Teacher")
print("2 Python Expert")
print("3 Travel Guide")
print("4 Lawyer")

assistant_choice = input("\nChoose Your Assistant : ")

print(roles[assistant_choice])

messages = []

messages.append(
        {
            "role": "system",
            "content": roles[assistant_choice]
        }
    )

while True:

    user_input = input("\nYou : ")
    # Save the user's message
    messages.append(
        {
            "role": "user",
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

    ai_reply = response.choices[0].message.content

    print("\nAI :", ai_reply)

    # Save the AI's reply
    messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )

    
