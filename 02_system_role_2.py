# role can be user , assistant and system ( we can control how llm should behave while answering)
# tempreate : (0 mean safe play , 2 mean the most creative  )

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL,
)


user_message = {
    "role": "user",
    "content": "Hey i love you !",
}

system_message = {
    "role": "system",
    "content": "You are my office colleague! which follow office rules",
}

messages = [system_message, user_message]

try:
    response = client.chat.completions.create(
        messages=messages,
        model=OPENAI_MODEL_NAME,
    )

    print(response.choices[0].message.content)

except Exception as e:
    print(f"An error occurred while calling the OpenRouter API,{e}")
    print(e)
