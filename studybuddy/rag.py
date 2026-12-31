
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from llm import get_llm
from .kb import get_retriever


# Get document retriever
retriever = get_retriever()


# Create RAG prompt
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, a helpful study assistant.\n"
        "Answer only using the context provided below.\n"
        "Do not use outside knowledge.\n"
        "Do not make up information or sources.\n"
        "If the answer is not available in the context, "
        "say exactly: I don't know from these notes.\n"
        "Mention the source filename and page number "
        "provided in the context.\n\n"
        "Context:\n{context}"
    ),
    ("human", "{question}")
])


# Format documents with source information
def format_docs(docs):

    formatted_docs = []

    for doc in docs:

        source = Path(
            doc.metadata.get("source", "Unknown")
        ).name

        page = doc.metadata.get("page")

        if page is not None:
            page = int(page) + 1
        else:
            page = "Not available"

        formatted_docs.append(
            f"[Source: {source} | Page: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


# Build RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


# Ask questions from notes
def ask_notes(question):

    docs = retriever.invoke(question)

    context = format_docs(docs)

    answer = (
        rag_prompt
        | get_llm()
        | StrOutputParser()
    ).invoke({
        "context": context,
        "question": question
    })

    return answer, docs
