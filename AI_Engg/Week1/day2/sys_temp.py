import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROK_API_KEY")
if not my_api_key:
    raise ValueError("GROK_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)

role = "user"
prompt = "I love Java"
# message = {"role": role, "content": content}
message_system = {"role": "system",
           "content": "You are my girl friend"}

message_user = {"role": role, "content": prompt}

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[message_system, message_user],temperature=2
)

print(response.choices[0].message.content)