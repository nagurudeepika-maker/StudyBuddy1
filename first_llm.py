import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7,
    max_tokens=2048
)

messages = [
    SystemMessage(content="You are StudyBuddy, a helpful and patient tutor. Explain concepts clearly, use simple examples, and quiz the user when asked.")
]

print("StudyBuddy is ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() in ["exit", "quit"]:
        print("Goodbye! Happy studying!")
        break

    messages.append(HumanMessage(content=user_input))
    response = llm.invoke(messages)
    messages.append(response)

    print(f"\nStudyBuddy:\n{response.content}\n")
    print("-" * 50)
