import os
from dotenv import load_dotenv
from groq import Groq



load_dotenv()
from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    phone:str
schema = Ticket.model_json_schema()
respponse_format = {
    "type": "json_object",
}
system_prompt=f"""Extract the personal info from the ticket ,Strictly  return the response in the following json schema format:{schema}"""

my_api_key = os.getenv("GROK_API_KEY")
if not my_api_key:
    raise ValueError("GROK_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
model="openai/gpt-oss-20b"
role = "user"

message_system = {
    "role": "system", 
    "content": system_prompt
    }
text = "Hi My Name is  Simon I bought the Iphone 14 pro max and I am facing some issues with the camera. " \
"The camera is not focusing properly and the pictures are coming out blurry. Can you please help me with this issue?" \
" My contact is email is abc@xyz.com and contact number 4441111"


message = {
    "role": role, 
    "content": text
    }

messages = [message_system,message]
prompt = f""" This is a custoomer ticket.Please extract the personal info from this.{text} """
message_user = {"role": role, "content": prompt}
response = client.chat.completions.create(model=model, messages=messages, response_format=respponse_format)
answer=response.choices[0].message.content
print(answer)


import json 
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.phone)
