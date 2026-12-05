"""
Whats the bad prompt can look like

BAD PROMPT : this is a user complaint => my laptop is not working . handle this




rules to write a good prompt

follow this in order
1. role
2. task
3. constrainsts
4. output format
5. zero/one shot
6. fallback


1. Role : who are you ? (domain related hona chaiye) for eg.  sr eng. responsible for reviewing code .


2.Task : what it have to do for eg . classification of issue . ( give it the clear action like in previous file of pydantic we gave it clear schema to give answer)

3. Constrains : Boundary should be defined for eg we defined that the categories can only be of the 3 types billing , faulty product , technical issue etc etc
and constraint it like don't solve any unrelated issue type thing


4. Output format : we can define the output format of things by using the pydantic or can say that answer in one word or one sentence .
we can define it in the prompt and say it to strictly return that format

5. Zero shot / one shot example : give examples in the prompt .
when examples more than one then its called few shots .

6.Fallback : if any unrelated issue which does not come under any category don't resolve it . or we can use the fallback to category if its not coming into any category ?  for eg return other keyword in category .



GOOD PROMPT :
"""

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


def llm_ans(prompt):
    message = {"role": "user", "content": prompt}

    message = [message]
    response = client.chat.completions.create(model=OPENAI_MODEL_NAME, messages=message)
    ans = response.choices[0].message.content

    return ans


bad_prompt = """

This is a user complaint : 
give me the number of the pretty girl working in the counter asap !!
Classify this 

"""

good_prompt = """

#ROLE 
You are a support assistant at mobile/laptop company.

#TASK
You have to classify the issue in the categoy 

#CONSTRAINT
You have to classify the issue in one of the three categories namely billing,technical and returning of product , and unrelated  

#OUTPUT FORMAT
The answer should be in one word only. The one word should be from one of the categories given the constraints


#ONE SHOT EXAMPLE : 
for instance if a user complains says he wants a refund then the category is return . 

This is the user complaint : 
my screen broken can i get a refund , 

"""


print(llm_ans(good_prompt))
