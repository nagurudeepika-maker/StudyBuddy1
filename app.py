
import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage
from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards

# Page settings
st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.write("Your friendly AI study assistant!")

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "display_messages" not in st.session_state:
    st.session_state.display_messages = []

# Sidebar
st.sidebar.title("Study Tools")

topic = st.sidebar.text_input("Enter a study topic")

# Explain button
if st.sidebar.button("Explain Topic"):
    if topic.strip():
        with st.spinner("Preparing your explanation..."):
            try:
                result = study_chain.invoke({
                    "topic": topic,
                    "level": "college"
                })
                st.session_state.explanation = result
            except Exception as e:
                st.sidebar.error(f"Error: {e}")
    else:
        st.sidebar.warning("Please enter a topic first.")

# Show explanation
if "explanation" in st.session_state:
    st.subheader("Topic Explanation and Revision Points")
    st.write(st.session_state.explanation)

st.sidebar.divider()

# Flashcards button
if st.sidebar.button("Generate Flashcards"):
    if topic.strip():
        with st.spinner("Creating flashcards..."):
            try:
                st.session_state.flashcards = make_flashcards(topic)
            except Exception as e:
                st.sidebar.error(f"Error: {e}")
    else:
        st.sidebar.warning("Please enter a topic first.")

# Display flashcards
if "flashcards" in st.session_state:
    st.subheader(f"Flashcards: {st.session_state.flashcards.topic}")

    for index, card in enumerate(st.session_state.flashcards.cards):
        with st.expander(f"Flashcard {index + 1}: {card.question}"):
            st.write("**Answer:**")
            st.write(card.answer)

st.sidebar.divider()

# Clear chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.chat_history = []
    st.session_state.display_messages = []
    st.rerun()

# Chat section
st.header("Chat with StudyBuddy")

# Display previous messages
for message in st.session_state.display_messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask StudyBuddy a question..."):

    st.session_state.display_messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("StudyBuddy is thinking..."):
            try:
                reply, updated_history = chat(
                    st.session_state.chat_history,
                    prompt
                )

                st.session_state.chat_history = updated_history
                st.markdown(reply)

                st.session_state.display_messages.append({
                    "role": "assistant",
                    "content": reply
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
