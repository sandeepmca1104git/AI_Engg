import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer
import sys

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROK_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
groq_model="openai/gpt-oss-20b"

model = SentenceTransformer("all-MiniLM-L6-v2") #784(size)
#Knowledge Base
documents = [
    "Employees receive 24 days of paid leave per year.",
   
    "Employees work from the office on Tuesday, Wednesday and Thursday. "
    "Monday and Friday are optional work-from-home days.",
   
    "Employees receive Rs 3000 per month for gym reimbursement.",
   
    "Employees can claim Rs 2000 per month for home internet.",
   
    "Employees have a 90 day notice period."
]
document_embedding = model.encode(documents)
print(sys.getsizeof(document_embedding))

def cosine_similarity(a,b):
    return np.dot(a,b)/(np.linalg.norm(a)* np.linalg.norm(b))


def ask_llm(question,context):
    print("LLM CALLED:")
    system_prompt="Answer in 1 line only"
    system_message={
    "role":"system",    
    "content":system_prompt
        }
    message={
        "role":"user",
        "content":question
    }
    messages=[system_message, message]
    response=client.chat.completions.create(model=groq_model, messages=messages)
    answer= response.choices[0].message.content
    return answer


# query="How much vaccation do I get"
query="paid leaves ?"

query_embedding=model.encode(query)

def retrieve(query_embedding):
    scores=[]
    for i,document in enumerate(document_embedding):
        score=cosine_similarity(query_embedding,document)
        scores.append((score,documents[i]))
    scores.sort(reverse=True)
    return scores[0]    

score,context=retrieve(query_embedding)
print(score)
print(context)
answer=ask_llm(query,context)
# print(answer)



# embedding=model.encode(text)
# print(embedding.shape)
# print(embedding[:10])

# t1="There are 24 vaccation pay"
# t2="There are 24 sick leaves"

# v1=model.encode(t1)
# v2=model.encode(t2)

# print(cosine_similarity(v1,v2))





