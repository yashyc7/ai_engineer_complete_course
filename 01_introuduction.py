from openai import OpenAI
import openai

client = OpenAI(base_url="http://127.0.0.1:8080", api_key="not-needed")


message = {
    "role": "user",
    "content": "what is the meaning of life?",
}

messages = [message]

try:
    response = client.chat.completions.create(
        messages=messages,
        model="Qwen/Qwen3.5-2B",
    )

    print(response.choices[0].message.content)

except openai.BadRequestError as e:
    print(f"An error occurred while calling the  API,{e}")
    print(e)
