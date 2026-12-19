import os
from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, m1
import json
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

    MAXI=10  # Maximum number of iterations to prevent infinite loops
    MAXI_STEPS=True
    for step in range(MAXI):

        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )

        message=response.choices[0].message
        messages.append(message)

        if not response.choices[0].message.tool_calls:
            MAXI_STEPS=False
            break

        for tool_call in response.choices[0].message.tool_calls:
            tool_name = tool_call.function.name
            try:
                tool_function = m1.get(tool_name)
                tool_args=json.loads(tool_call.function.arguments or "{}")
                result=tool_function(**tool_args) if tool_function else None
    
            except Exception as e:
                result = f"Error occurred while calling tool '{tool_name}': {str(e)}"

            if MAXI_STEPS:
                messages.append({
                    "role": "tool",
                    "content":"MAX STEPS REACHED. STOPPING TOOL CALLS."
                })
                continue

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result) if result is not None else f"Tool '{tool_name}' not found."
            })



    print(f"AI:{response.choices[0].message.content}")