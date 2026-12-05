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


client = OpenAI(base_url=OPENAI_BASE_URL, api_key=OPENAI_API_KEY)


prompt_1 = {"role": "user", "content": "hi"}
prompt_2 = {"role": "user", "content": "Whats the meaning of the life"}
prompt_3 = {"role": "user", "content": "who was heisenberg?"}

prompts = [prompt_1, prompt_2, prompt_3]

for prompt in prompts:
    message = [prompt]
    response = client.chat.completions.create(
        messages=message, model=OPENAI_MODEL_NAME, max_completion_tokens=70
    )
    print(response.choices[0].message.content)
    print()
    usage = response.usage
    print(
        f"\n prompt-> {prompt.get('content')} \nprompt tokens = {usage.prompt_tokens} prompt token details = {usage.prompt_tokens_details} ,\n`response tokens = {usage.completion_tokens},response tokens details = {usage.completion_tokens_details} ,\ntotal tokens = {usage.prompt_tokens}+{usage.completion_tokens} finish reason = {response.choices[0].finish_reason}"
    )

# if we give here the max tokens arg it would limit response
# response = client.chat.completions.create(messages=message, model=OPENAI_MODEL_NAME,max_tokens=50)
# if naturally stop then the finish reason would be "stop"
# for eg see here
#  prompt-> hi
# prompt tokens = 5 prompt token details = PromptTokensDetails(audio_tokens=None, cache_write_tokens=None, cached_tokens=0, image_tokens=None, text_tokens=None) ,
# `response tokens = 10,response tokens details = None ,
# total tokens = 5+10 finish reason = stop


# ****************************************************************************************************************************************************

# but in this case we used the max_token argument which forcefully stop the model to answer which would be is "length"
#     That's an excellent question, as the answer has two very different, yet fascinating, meanings depending on the context.

# The most common answers are:

# ### 1. Werner Heisenberg (The Scientist)

# This is the original and most historically significant Heisenberg.

# **Who he was:** Werner Karl Heisenberg (1901-1976) was a German theoretical physicist and one of the key pioneers of **quantum mechanics**. He is universally regarded as one of the most important physicists of the 20th century.

# **What he is famous for:**

# - **The Uncertainty Principle (Heisenberg's Uncertainty Principle):** This is his most famous contribution. It states that there is a fundamental limit to how precisely we can know certain pairs of physical properties of a particle—like its **position** and **momentum** (or speed). The more accurately you know one, the less accurately you can know the other. This isn't a limitation of our measuring tools; it's a fundamental law of nature.
#     - *Example:* You cannot simultaneously know both exactly where an electron is *and* exactly how fast it is moving.

# - **Matrix Mechanics:** Heisenberg created an entirely new mathematical framework for quantum mechanics (simultaneously with Schrödinger's wave mechanics) that used matrices and linear algebra to describe the behavior of atoms.

# - **Nobel Prize in Physics (1932):** He won the Nobel Prize "for the creation of quantum mechanics."

# - **Role in WWII:** He led the German nuclear energy project (the "Uranium Club") during World War II. The extent of his involvement, his personal feelings about the bomb, and whether he deliberately delayed or failed to create an atomic bomb for Nazi Germany is a complex and fiercely debated topic among historians.

# ### 2. "Heisenberg" (The Fictional Character)

# This is the name most people recognize today from popular culture.

# **Who he is:** The secret alias of **Walter White**, the main character of the critically acclaimed television series *Breaking Bad*.

# **Why he used the name:**
# - **Anonymity:** Walter White, a mild-mannered high school chemistry teacher, uses the alias "Heisenberg" to conceal his identity while secretly producing and selling high-purity crystal meth.
# - **Respect and Fear:** The name becomes a symbol of power and fear in the criminal underworld. It's a reference to the scientist's uncertainty principle, suggesting the character is unpredictable, unknowable, and always several steps ahead.
# - **A Nod to Chemistry:** The choice is a direct reference to the physicist, tying into Walter White's background as a brilliant chemist.

# **The character's significance:**
# - Heisenberg represents Walter White's transformation from a passive, sympathetic victim into a ruthless, egotistical, and dominant figure—the "One Who Knocks."
# - The name is a powerful symbol of his dual identity and his descent into crime.

# ---

# ### In Summary:

# | | **Werner Heisenberg (Real Person)** | **"Heisenberg" (Fictional Character)** |
# | :--- | :--- | :--- |
# | **Who** | A Nobel Prize-winning German physicist | The alias of Walter White in *Breaking Bad* |
# | **Field** | Quantum Mechanics (Physics) | Chemistry / Drug Trade |
# | **Famous For** | The Uncertainty Principle | "Say my name." |
# | **Context** | 20th-century science, WWII history | Modern television drama |

# So, if you're talking about **physics**, you mean the scientist. If you're talking about **TV**, you mean the drug kingpin. And if you're talking about **uncertainty**, you're talking about both.


#  prompt-> who was heisenberg?
# prompt tokens = 9 prompt token details = PromptTokensDetails(audio_tokens=None, cache_write_tokens=None, cached_tokens=0, image_tokens=None, text_tokens=None) ,
# `response tokens = 750,response tokens details = None ,
# total tokens = 9+750 finish reason = stop
