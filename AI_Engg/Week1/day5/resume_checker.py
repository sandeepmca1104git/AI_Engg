import os
from dotenv import load_dotenv
from groq import Groq



load_dotenv()
from pydantic import BaseModel
class resume_checker(BaseModel):
    name:str
    email:str
    expereince:str
    role:str
    skill:str
    location:str
    edu:str
    certification:str
    responsibility:str

schema = resume_checker.model_json_schema()
response_format = {
    "type": "json_object",
}
system_prompt=f"""Extract the info from the resume , Then verify whether this resume is shortlisted or not in the following json schema format:{schema}"""

my_api_key = os.getenv("GROK_API_KEY")
if not my_api_key:
    raise ValueError("GROK_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
model="openai/gpt-oss-20b"
role = "user"


def llm_ans(prompt):
    message = {
        "role":"user",
        "content":prompt
    }
    messages=[message]
    response=client.chat.completions.create(model=model,messages=messages)
    ans=response.choices[0].message.content  
    return ans

#Improve Promp by adding Role ,TASK,Constaint
bad_prompt=""" #Role:You are support assistant at electricity department
#TASK: you have to classify the issue in a category 
#Constaint: You have to cateogry namely billing , technical ,admin
#OTPUT Format : your answer should be in one word only.The one word should be one one of the categories given in constraints
#Example:Forinstance if he wants refund then category is billing
#Fallback:if issue is unrelated to the categories mentioned in constraints ,then the answer should be OTHER
 This is user complaint :Bill is overcharged
 """
print(llm_ans(bad_prompt))  






# message_system = {
#     "role": "system", 
#     "content": system_prompt
#     }
# text = "Hi My Name is  Simon I bought the Iphone 14 pro max and I am facing some issues with the camera. " \
# "The camera is not focusing properly and the pictures are coming out blurry. Can you please help me with this issue?" \
# " My contact is email is abc@xyz.com and contact number 4441111"


# message = {
#     "role": role, 
#     "content": text
#     }

# messages = [message_system,message]
# prompt = f""" This is a custoomer ticket.Please extract the personal info from this.{text} """
# message_user = {"role": role, "content": prompt}
# response = client.chat.completions.create(model=model, messages=messages, response_format=respponse_format)
# answer=response.choices[0].message.content
# print(answer)


# import json 
# raw_json=answer
# data_file=json.loads(raw_json)
# ticket=Ticket(**data_file)

# print(ticket.name)
# print(ticket.email)
# print(ticket.phone)
