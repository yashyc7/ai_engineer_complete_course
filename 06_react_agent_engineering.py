"""
REACT = > meaning reasoning + action.
(it runs in loop untill goal is reached)

for eg we need the latest data we use tool calling here
right to fetch latest data right.

gpt gives the data based on two data
1. historical data ( on which it is trained )
2. tools (finds the latest data or search the web about it)

PROMPT PADHKE LLM KHUD REASON KARKE DECIDE KARTA HAI AND TOOLS PE LOOP KARKE ANSWER LAATA HAI


"""

import os
import re
import time

from dotenv import load_dotenv
from openai import OpenAI

# Step 1: Load environment variables
dotenv_loaded = load_dotenv()

print(f"Dotenv loaded: {dotenv_loaded}")

# Step 2: Read environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")


client = OpenAI(base_url=OPENAI_BASE_URL, api_key=OPENAI_API_KEY)


def get_product_price(product: str) -> int:
    product = "".join(product.lower().split())
    if product == "iphone17":
        return 1000
    elif product == "iphone15":
        return 500
    else:
        return 0


def calculator(expression):
    try:
        return eval(expression)
    except (ArithmeticError, SyntaxError, NameError, TypeError) as e:
        return f"calc error! {e}"


tools = {"get_product_price": get_product_price, "calculator": calculator}

system_prompt = """
You are a shopping assistant. 

you have these tools : 
get_product_price(product)
calculator(expression)

IMPORTANT:
Call tools exactly like these examples : 

Action : get_product_price("iPhone 17")
Action calculator("5000-1000")

Never write : 
get_product_price(product="iphone17")

Follow these rules: 
1. Decide what you need to do next. 
2. call only the tool at a time 
3. After writing an action , STOP immediately.
4. Never guess or invent a tool result. 
5. Wait untill you receive an Observation . 
6. Then decide your next action . 
7. When the task is cmoplete , give the final answer. 


Format : 
Thought : What you need to do 
Action : tool_Name(argument)

When finished :
Final answer = your answer

"""


def run_agent(question):

    sys_prompt = {"role": "system", "content": system_prompt}

    user_prompt = {"role": "user", "content": question}

    messages = [sys_prompt, user_prompt]

    for step in range(5):  # loop only 5 times is allowed
        print("\n-----------------------")
        print("STEP", step + 1)
        print("------------------------")
        response = client.chat.completions.create(
            model=OPENAI_MODEL_NAME, messages=messages, temperature=0
        )
        answer = response.choices[0].message.content

        print(answer)

        # Agent has finished
        if answer.lstrip().lower().startswith("final answer"):
            break

        # if not find the action what it asked

        match = re.search(r"Action:\s*(\w+)\((.*?)\)", answer)

        if match:
            tool_name = match.group(1)

            tool_input = match.group(2)

            tool_input = tool_input.strip()

            tool_input = tool_input.strip('"')

            # run the tool :
            if tool_name in tools:
                tool = tools[tool_name]
                observation = tool(tool_input)
            else:
                observation = "Tool not found "

            print("Observation:", observation)

            ## add the llm response to the memory

            messages.append({"role": "assistant", "content": answer})

            # Give the tool result back to llm
            messages.append(
                {"role": "user", "content": "Observation: " + str(observation)}
            )
            time.sleep(3)


prompt = "I have 5000 rupeess. What is the price of the iphohne 17? and how much money will i have left in the end "

run_agent(prompt)
