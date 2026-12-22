import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

st.set_page_config(page_title="StudyBuddy AI", page_icon="📚")
st.title("📚 StudyBuddy AI")

MODES = {
    "Concept Explainer": "You are StudyBuddy, a patient tutor. Explain topics simply with real-world analogies and clear examples.",
    "Quiz Master": "You are StudyBuddy, a quiz coach. Ask the user one multiple-choice or short-answer question at a time on their topic, wait for their answer, grade it, and then ask the next question.",
    "Notes Summarizer": "You are StudyBuddy. Turn any notes or text the user pastes into concise bullet points, key takeaways, and 3 flashcards."
}

mode = st.sidebar.selectbox("Choose Study Mode", list(MODES.keys()))

if st.sidebar.button("Clear Chat") or st.session_state.get("current_mode") != mode:
    st.session_state.current_mode = mode
    st.session_state.messages = [SystemMessage(content=MODES[mode])]

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.7, max_tokens=2048)

for msg in st.session_state.messages[1:]:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(msg.content)

if prompt := st.chat_input("Ask a question, pick a quiz topic, or paste notes..."):
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = llm.invoke(st.session_state.messages)
        st.markdown(response.content)
    st.session_state.messages.append(AIMessage(content=response.content))
