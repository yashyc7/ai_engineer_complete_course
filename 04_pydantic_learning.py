import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

# Step 1: Load environment variables
dotenv_loaded = load_dotenv()

print(f"Dotenv loaded: {dotenv_loaded}")

# Step 2: Read environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")


client = OpenAI(base_url=OPENAI_BASE_URL, api_key=OPENAI_API_KEY)


class Ticket(BaseModel):
    name: str
    email: str
    category: str


schema = Ticket.model_json_schema()  # created schema for basemodel class

response_format = {"type": "json_object"}  # store response format

message_system = {
    "role": "system",
    "content": f"categories can only be working or not working and in final Return output in json format strictly matching this schema {schema} ",
}


text = "my name is pratyush . i have an iphone which is not working at all . my address is delhi . my email is abc@gmail.com . my contact number is 82134"


prompt = f"This is the customer ticket . please extract the personal information from this text {text}"

message = [message_system, {"role": "user", "content": prompt}]

response = client.chat.completions.create(
    model=OPENAI_MODEL_NAME, messages=message, response_format=response_format
)

answer = response.choices[0].message.content
print(answer)
