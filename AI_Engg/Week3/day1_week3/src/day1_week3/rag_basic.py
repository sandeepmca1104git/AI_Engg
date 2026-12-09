import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROK_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
model="openai/gpt-oss-20b"
role = "user"



# def ask_llm(question):
#     print("LLM CALLED:")
#     system_prompt="Answer in 1 line only"
#     system_message={
#     "role":"system",    
#     "content":system_prompt
#         }
#     message={
#         "role":"user",
#         "content":question
#     }

#     messages=[system_message, message]
    # response=client.chat.completions.create(model=model, messages=messages)
    # answer= response.choices[0].message.content
    # print(answer)

# question="Do you know padho with pratush?"
# ask_llm(question)

####RAG BASIC
#Step1 
knowledge_base = {
    "age":"Pratyush age is 25",
    "name":"Pratyush",
    "city":"Pratyush lives in Bangalore",
}

#Step2  Retriveal  
def retrieve_info(question):
    question = question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "name" in question:
        return knowledge_base["name"]
    elif "city" in question:
        return knowledge_base["city"]
    else:
        return None
       


def ask_llm2(question):
    print("LLM RAG Initiated:")
    context = retrieve_info(question)

    system_prompt=f"""Answer in 1 line only,Answer based on the context provided.Do not hallucinate. Context:{context}""" 
    system_message={
    "role":"system",
    "content":system_prompt
    }
    message={
        "role":"user",
        "content":question
    }
    messages=[system_message, message]
    response=client.chat.completions.create(model=model, messages=messages)
    answer = response.choices[0].message.content
    print("LLM RAG response:")
    print(answer)


# question = "Do you know padho with pratush age?"
question2 = "Do you know pratush city?"
# question3 = "Do you know how old is pratush ?"
ask_llm2(question2)

