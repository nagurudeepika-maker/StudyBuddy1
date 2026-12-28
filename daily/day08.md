# Day 8 – Document Loading and Summarization

## 1. What I Learned

- What is a LangChain Document?
- `page_content` stores the actual text.
- `metadata` stores information such as source, page number and title.
- How to load PDF, TXT and web documents using LangChain document loaders.
- What is Stuff summarization?
- What is Map-Reduce summarization?
- How to split large documents into smaller chunks.

## 2. Document Loaders

I practiced loading:
- PDF files using `PyPDFLoader`.
- TXT files using `TextLoader`.
- Web pages using `WebBaseLoader`.

## 3. Stuff vs Map-Reduce

| Stuff Summarization | Map-Reduce Summarization |
|---|---|
| Sends all text together to the LLM. | Divides text into smaller chunks. |
| Simple and fast for small documents. | Useful for large documents. |
| Uses one main summarization request. | Summarizes chunks and combines results. |
| May exceed context limits for large documents. | Handles large documents in stages. |

## 4. Practical Implementation

- Created `studybuddy/loaders.py`.
- Implemented `load_all()` to load PDF and TXT files.
- Created `summarise_chain` for Stuff summarization.
- Implemented `map_reduce_summary()` for Map-Reduce summarization.
- Tested document loading and both summarization methods.
- Integrated the **Summarise My Notes** button into the Streamlit application.
- Successfully displayed the notes summary in StudyBuddy.

## 5. Key Learning

I learned how to build a document summarization system using LangChain. I also understood how Map-Reduce helps process large documents by splitting them into smaller chunks.

**Day 8 completed – 14DaysOfAIAgents Challenge!**