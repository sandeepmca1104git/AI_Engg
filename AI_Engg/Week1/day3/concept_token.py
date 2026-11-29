import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROK_API_KEY")
if not my_api_key:
    raise ValueError("GROK_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)

role = "user"
prompt1 = "Hi"
prompt2 = "Explain time travel in Detail within 5 lines"
prompt3 = "write a 5 lines  on the history of AI"
prompts = [prompt1, prompt2, prompt3]
i=0;
for prompt in prompts:
    message = {"role": role,
               "content": prompt
               }
    messages=[message]
    response = client.chat.completions.create(model="openai/gpt-oss-20b",messages=messages,temperature=0,max_tokens=50)
    usage =response.usage
    i+=1
    print(f"Prompt {i}: {prompt}--> your tokens : {usage.prompt_tokens},completion_tokens:{usage.completion_tokens} total_tokens:{usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")


    # message_user = {"role": role, "content": prompt}

    # response = client.chat.completions.create(
    #     model="openai/gpt-oss-20b",
    #     messages=[message_system, message_user],temperature=2
    # )

#     print(response.choices[0].message.content)

# # message = {"role": role, "content": content}
# message_system = {"role": "system",
#            "content": "You are my girl friend"}

# message_user = {"role": role, "content": prompt}

# response = client.chat.completions.create(
#     model="openai/gpt-oss-20b",
#     messages=[message_system, message_user],temperature=2
# )

print(response.choices[0].message.content)