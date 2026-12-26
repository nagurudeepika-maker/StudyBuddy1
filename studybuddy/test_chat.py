
from studybuddy.chat import chat, SYSTEM_MESSAGE

history = [SYSTEM_MESSAGE]

print("StudyBuddy is ready! Type 'exit' to stop.")

while True:
    user_text = input("\nYou: ")

    if user_text.lower() in {"exit", "quit"}:
        print("StudyBuddy: Keep learning! Goodbye!")
        break

    reply, history = chat(history, user_text)

    print("StudyBuddy:", reply)
