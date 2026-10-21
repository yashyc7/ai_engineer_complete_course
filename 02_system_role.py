
import os

from dotenv import load_dotenv
from openai import OpenAI

# Step 1: Load environment variables
dotenv_loaded = load_dotenv()

print(f"Dotenv loaded: {dotenv_loaded}")

# Step 2: Read environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")

# Step 3: Debug environment variables
print(f"API key exists: {bool(OPENAI_API_KEY)}")
print(f"Model: {OPENAI_MODEL_NAME}")
print(f"Base URL: {OPENAI_BASE_URL}")

# Step 4: Validate configuration
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing from .env")

if not OPENAI_MODEL_NAME:
    raise ValueError("OPENAI_MODEL_NAME is missing from .env")

# Step 5: Define conversation
system_message = {
    "role": "system",
    "content": "You are my sweet girlfriend!"
}

user_message = {
    "role": "user",
    "content": "Hey, I love you"
}

messages = [system_message, user_message]

# Step 6: Initialize client and send request
try:
    client = OpenAI(
        base_url=OPENAI_BASE_URL,
        api_key=OPENAI_API_KEY
    )

    print("OpenAI client initialized successfully!")

    response = client.chat.completions.create(
        messages=messages,
        model=OPENAI_MODEL_NAME
    )

    print("\nAssistant response:")
    print(response.choices[0].message.content)

except Exception as e:
    print(f"\nError type: {type(e).__name__}")
    print(f"Error message: {e}")
    raise
