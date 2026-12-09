import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer


# load_dotenv()

# my_api_key = os.getenv("GROQ_API_KEY")
# if not my_api_key:
#     raise ValueError("GROK_API_KEY is not set in the environment variables.")

# client = Groq(api_key=my_api_key)
# model="openai/gpt-oss-20b"
# role = "user"


model = SentenceTransformer("all-MiniLM-L6-v2") #784(size)
text ="Machine learning is fun"

# embedding=model.encode(text)
# print(embedding.shape)
# print(embedding[:10])

def cosine_similarity(a,b):
    return np.dot(a,b)/(
    np.linalg.norm(a)* np.linalg.norm(b)
    )

t1="There are 24 vaccation pay"
t2="There are 24 sick leaves"

v1=model.encode(t1)
v2=model.encode(t2)

print(cosine_similarity(v1,v2))





