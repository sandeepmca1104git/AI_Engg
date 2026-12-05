import os
import re
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-20b"


# ---- Tools ----
def get_product_price(product):
    prices = {"iphone 17": 1000, "iphone 15": 500}
    return prices.get(product.lower().strip(), 0)


def calculator(expression):
    if not re.fullmatch(r"[\d\s+\-*/().]+", expression):
        return "Calc Error: invalid expression"
    try:
        return eval(expression, {"__builtins__": {}}, {})
    except Exception:
        return "Calc Error!!!"


available_tools = {
    "get_product_price": get_product_price,
    "calculator": calculator,
}

# ---- Tool schemas the model sees ----
tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "get_product_price",
            "description": "Get the price of a product in rupees.",
            "parameters": {
                "type": "object",
                "properties": {
                    "product": {"type": "string", "description": "e.g. 'iphone 17'"}
                },
                "required": ["product"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate an arithmetic expression, e.g. '5000-1000'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string"}
                },
                "required": ["expression"],
            },
        },
    },
]

system_prompt = "You are a shopping assistant. Use the tools to get prices and do math. Never guess prices."


def run_agent(question, max_steps=6):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ]

    for step in range(max_steps):
        print(f"\n--- Step {step + 1} ---")
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools_schema,
            tool_choice="auto",
            temperature=0,
        )
        msg = response.choices[0].message

        # No tool calls means the model is done
        if not msg.tool_calls:
            print("Final Answer:", msg.content)
            return msg.content

        # Add the assistant's tool-call message to history
        messages.append({
            "role": "assistant",
            "content": msg.content or "",
            "tool_calls": [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in msg.tool_calls
            ],
        })

        # Run each requested tool and send results back
        for tc in msg.tool_calls:
            name = tc.function.name
            args = json.loads(tc.function.arguments or "{}")
            print(f"Action: {name}({args})")

            func = available_tools.get(name)
            result = func(**args) if func else "Tool not found"
            print("Observation:", result)

            messages.append({
                "role": "tool",
                "tool_call_id": tc.id,
                "content": str(result),
            })

    print("Stopped: max steps reached.")


run_agent("I have 5000 rupees, what is the price of an iphone 17? How much money will I have left?")