import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROK_API_KEY")
if not my_api_key:
    raise ValueError("GROK_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)

role = "user"
content = "Who is Virat Kohli?"
message = {"role": role, "content": content}

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[message]
)

print(response.choices[0].message.content)

print(response.choices[1].message.content)