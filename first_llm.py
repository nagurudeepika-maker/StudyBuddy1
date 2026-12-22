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

MODES = {
    "1": ("Concept Explainer", "You are StudyBuddy, a patient tutor. Explain topics simply with real-world analogies and clear examples."),
    "2": ("Quiz Master", "You are StudyBuddy, a quiz coach. Ask the user one multiple-choice or short-answer question at a time on their topic, wait for their answer, grade it, and then ask the next question."),
    "3": ("Notes Summarizer", "You are StudyBuddy. Turn any notes or text the user pastes into concise bullet points, key takeaways, and 3 flashcards.")
}

print("=== Welcome to StudyBuddy ===")
print("1. Concept Explainer")
print("2. Quiz Master")
print("3. Notes Summarizer")

choice = input("\nChoose a mode (1-3): ").strip()
mode_name, system_prompt = MODES.get(choice, MODES["1"])

messages = [SystemMessage(content=system_prompt)]
print(f"\n[{mode_name} Mode Active] Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() in ["exit", "quit"]:
        print("Goodbye! Keep up the great studying!")
        break

    messages.append(HumanMessage(content=user_input))
    response = llm.invoke(messages)
    messages.append(response)

    print(f"\nStudyBuddy:\n{response.content}\n")
    print("-" * 50)
