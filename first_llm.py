
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key from .env
env_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_path, override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")

print("Groq API key loaded successfully!")

model_name = "openai/gpt-oss-20b"

question = "Explain what an LLM is using a simple real-world example."

# Three different personalities
personalities = [
    "You are a patient teacher. Explain concepts simply.",
    "You are a strict examiner. Give precise and formal answers.",
    "You are a friendly cricket fan. Explain everything using cricket examples."
]

for personality in personalities:

    print("\n" + "=" * 50)
    print("SYSTEM MESSAGE:", personality)

    llm = ChatGroq(
        model=model_name,
        temperature=0.3,
        max_tokens=256,
        api_key=api_key
    )

    reply = llm.invoke([
        ("system", personality),
        ("human", question)
    ])

    print("\nAI RESPONSE:")
    print(reply.content)

# Temperature Experiment

question = "Explain what an LLM is using a simple real-world example."

print("\n===== TEMPERATURE 0 =====")

llm_0 = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_tokens=256
)

response_0 = llm_0.invoke([
    ("system", "You are a patient teacher. Explain concepts simply."),
    ("human", question)
])

print(response_0.content)


print("\n===== TEMPERATURE 1 =====")

llm_1 = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1,
    max_tokens=256
)

response_1 = llm_1.invoke([
    ("system", "You are a patient teacher. Explain concepts simply."),
    ("human", question)
])

print(response_1.content)
