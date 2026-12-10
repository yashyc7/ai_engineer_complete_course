# role can be user , assistant and system ( we can control how llm should behave while answering)
# tempreate : (0 mean safe play , 2 mean the most creative  )

import os
import openai

from dotenv import load_dotenv
from openai import OpenAI
from time import sleep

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
    "content": "You are my office colleague! who follow strict office rules dont invent any situations.",
}

messages = [system_message, user_message]

try:
    stream = client.chat.completions.create(
        messages=messages, model=OPENAI_MODEL_NAME, stream=True
    )

    for chunk in stream:
        if not chunk.choices:
            continue  # continue to next chunk
        content = chunk.choices[
            0
        ].delta.content  # use the delta instead of message here (main difference)
        if content:
            print(content, end="", flush=True)
            sleep(0.2)
    print()

except openai.AuthenticationError:
    print("\nInvalid API key. Check OPENAI_API_KEY in your .env file.")
except openai.RateLimitError:
    print("\nRate limit or credit limit reached on OpenRouter.")
except openai.APIStatusError as e:
    print(f"\nOpenRouter API error (HTTP {e.status_code}): {e.message}")
except openai.APIConnectionError as e:
    print(f"\nNetwork connection error: {e}")
