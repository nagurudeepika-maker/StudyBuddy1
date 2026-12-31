
import streamlit as st

from studybuddy.chat import chat
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    map_reduce_summary
)

from studybuddy.loaders import load_all
from studybuddy.rag import ask_notes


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


# Explain Topic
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


# Display explanation
if "explanation" in st.session_state:
    st.subheader("Topic Explanation and Revision Points")
    st.write(st.session_state.explanation)


st.sidebar.divider()


# Summarise My Notes
if st.sidebar.button("Summarise My Notes"):
    with st.spinner("Loading and summarising your notes..."):
        try:
            documents = load_all("data")

            if documents:
                result = map_reduce_summary(documents)
                st.session_state.document_summary = result
            else:
                st.sidebar.warning(
                    "No PDF or TXT files found in data folder."
                )

        except Exception as e:
            st.sidebar.error(f"Error: {e}")


# Display summary
if "document_summary" in st.session_state:
    st.subheader("Your Notes Summary")
    st.write(st.session_state.document_summary)


st.sidebar.divider()


# Generate Flashcards
if st.sidebar.button("Generate Flashcards"):
    if topic.strip():
        with st.spinner("Creating flashcards..."):
            try:
                st.session_state.flashcards = make_flashcards(topic)

            except Exception as e:
                st.sidebar.error(f"Error: {e}")
    else:
        st.sidebar.warning("Please enter a study topic first.")


# Display flashcards
if "flashcards" in st.session_state:
    st.subheader(
        f"Flashcards: {st.session_state.flashcards.topic}"
    )

    for index, card in enumerate(
        st.session_state.flashcards.cards
    ):
        with st.expander(
            f"Flashcard {index + 1}: {card.question}"
        ):
            st.write("**Answer:**")
            st.write(card.answer)


st.sidebar.divider()


# Ask My Notes (RAG)
st.sidebar.subheader("Ask My Notes")

question = st.sidebar.text_input(
    "Ask a question from your notes",
    key="notes_question"
)

if st.sidebar.button("Find Answer"):
    if question.strip():
        with st.spinner("Searching your notes..."):
            try:
                answer, sources = ask_notes(question)

                st.session_state.notes_answer = answer
                st.session_state.notes_sources = sources

            except Exception as e:
                st.sidebar.error(f"Error: {e}")
    else:
        st.sidebar.warning("Please enter a question.")


# Display answer
if "notes_answer" in st.session_state:
    st.subheader("Answer from Your Notes")

    st.write(st.session_state.notes_answer)

    with st.expander("View Sources"):
        for index, doc in enumerate(
            st.session_state.notes_sources,
            start=1
        ):
            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page")

            if page is not None:
                page = int(page) + 1
            else:
                page = "Not available"

            st.write(f"**Source {index}:** {source}")
            st.write(f"**Page:** {page}")
            st.write("---")


st.sidebar.divider()


# Clear Chat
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
