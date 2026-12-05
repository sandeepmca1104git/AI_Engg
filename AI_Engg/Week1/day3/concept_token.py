import os
import re
from time import sleep
from dotenv import load_dotenv
from groq import Groq, BadRequestError

load_dotenv()

my_api_key = os.getenv("GROK_API_KEY") or os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROK_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"


# Tool
def get_product_price(product):
    if product == "iphone 17":
        return 1000
    elif product == "iphone 15":
        return 500
    else:
        return 0


def calculator(expr):
    try:
        return eval(expr)
    except:
        return "Calc Error!!!"


tools = {
    "get_product_price": get_product_price,
    "calculator": calculator,
}

system_prompt = f"""
You are shopping assistant 
you have these tools :
calculator(expr)
IMPORTANT:
call tools exactly like these examples:
Action:get_product_price("iphone 17")
Action:calculator("5000-1000")

Never write :
get_product_price(product="iphone 17")
Follow these rules:
1.Decide what you need to do next 
2.call Only one tool at a time
3.After writing an action ,STOP immediately
4.Never guess ot invent a tool result 
5.Wait until you receive an Observation
6.Then decide your next action

Format :
Thought:what you need to do 
Action:tool_name(argument)

When finished:

Final Answer:your answer

"""


def run_agent(question):
    messages = [
        {
            "role": "system",
            "content": system_prompt,
        },
        {
            "role": "user",
            "content": question,
        },
    ]
    for step in range(5):
        print("\n---")
        print("Step", step + 1)
        print("\n---")
        try:
            reposne = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0,
                stop=["Observation:"],
            )
            answer = reposne.choices[0].message.content or ""
        except BadRequestError as e:
            err_code = ((getattr(e, "body", {}) or {}).get("error") or {}).get("code")
            if err_code == "tool_use_failed":
                messages.append({
                    "role": "user",
                    "content": "Do not use native tool calling. Write plain text only: Thought: ... then Action: tool_name(\"arg\") or Final Answer: ...",
                })
                continue
            raise

        print(answer)

        # Agent
        if "Final Answer:" in answer:
            break

        # Find Action
        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer,
        )

        if match:
            tool_name = match.group(1)
            tool_input = match.group(2)
            tool_input = tool_input.strip()
            tool_input = tool_input.strip('"')

            # Run the tool
            if tool_name in tools:
                tool = tools[tool_name]
                observation = tool(tool_input)
            else:
                observation = "Tool not found"

            print("Observation:", observation)

            # Add LLM response to memory
            messages.append({
                "role": "assistant",
                "content": answer,
            })

            # Give tool result back to LLM
            messages.append({
                "role": "user",
                "content": "Observation:" + str(observation),
            })
            sleep(3)


prompt = f"""
 I have 5000 rupees , what is the price of an iphone 17? how much money will I have left?
"""
run_agent(prompt)