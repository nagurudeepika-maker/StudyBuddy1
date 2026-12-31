
# Day 11 - Build RAG Chatbot with Sources

## Date
31-12-2026

## Objective
Build a Retrieval-Augmented Generation (RAG) chatbot that answers questions using personal study documents and displays source information.

## Topics Learned
1. What is Retrieval-Augmented Generation (RAG)?
2. Document retrieval using LangChain.
3. Connecting retrievers with LLMs.
4. Creating RAG chains using LCEL.
5. Displaying document sources and page numbers.
6. Integrating RAG into Streamlit.

## Implementation

### 1. RAG Chatbot
Created `studybuddy/rag.py`.

Implemented:
- Retrieved relevant document chunks using Chroma.
- Created a RAG prompt using ChatPromptTemplate.
- Formatted documents with source filenames and page numbers.
- Connected the retriever, prompt, LLM and output parser.
- Created an `ask_notes()` function.

### 2. Source Information
The chatbot displays:
- Source filename.
- PDF page number.
- Retrieved document information.

### 3. Unknown Question Handling
Added instructions to answer only from the available notes.

If the answer is not available, the chatbot responds:

"I don't know from these notes."

### 4. Streamlit Integration
Updated `app.py` and added the Ask My Notes feature.

Features:
- Enter questions about study notes.
- Generate answers using RAG.
- Display answers in the Streamlit application.
- View source filenames and page numbers in an expandable section.

## Testing

Tested the following questions:

1. What is machine learning?
2. How do computers learn from data?
3. What is supervised learning?
4. What is unsupervised learning?
5. What is reinforcement learning?
6. What is quantum computing?
7. What is the capital of Japan?

### Test Results
- Relevant questions were answered using the study documents.
- PDF and TXT sources were retrieved.
- Source filenames and page information were displayed.
- Unsupported questions returned "I don't know from these notes."

## Files Created or Updated

- `studybuddy/rag.py`
- `app.py`
- `test_rag.py`
- `daily/day11.md`

## Outcome

Successfully built and integrated a RAG chatbot into StudyBuddy AI.

The application can answer questions from personal study documents, retrieve relevant information, and display source details.

## Day 11 Status
Completed
