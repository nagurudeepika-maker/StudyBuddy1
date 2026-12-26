
from langchain_core.messages import SystemMessage, HumanMessage
from llm import get_llm


SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study helper for beginners.

    Rules:
    1. Explain topics using simple words.
    2. Encourage the learner.
    3. Give clear step-by-step explanations.
    4. Ask a check-your-understanding question
       at the end of every explanation.
    5. Do not make up information.
    """
)


def chat(history, user_text):
    llm = get_llm()

    if not history:
        history = [SYSTEM_MESSAGE]

    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)

    history.append(reply)

    # Keep system message + last 4 messages
    system_message = history[0]
    recent_messages = history[1:][-4:]
    history = [system_message] + recent_messages

    return reply.content, history
