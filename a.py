import os
from openai import OpenAI
from dotenv import load_dotenv

messages=[]
messages.append({"role": "system", "content": "Act like a very humble agent and respond to users question concisely and politely. If you don't know the answer, say 'I'm sorry, I don't know the answer to that question.' Do not make up answers."})

load_dotenv()  # Load environment variables from .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    messages.append({"role": "assistant", "content": response.choices[0].message.content})

    print(f"AI:{response.choices[0].message.content}")

