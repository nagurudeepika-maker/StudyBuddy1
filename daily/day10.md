\# Day 10 – Vector Stores and Retrievers



\## 1. Topics Learned



Today I learned about:



1\. Vector Stores

2\. Chroma Vector Database

3\. Embeddings

4\. Semantic Search

5\. Similarity Search

6\. Maximum Marginal Relevance (MMR)

7\. Document Retrieval

8\. Persistent Storage

9\. Retrievers



\## 2. What is a Vector Store?



A vector store is a database that stores information in the form of numerical vectors called embeddings.



It helps AI applications find relevant information based on meaning.



Example:

When a user asks "What is machine learning?", the vector store searches for documents containing related information.



\## 3. What is Chroma?



Chroma is a vector database used to store and search document embeddings.



In StudyBuddy, I used Chroma to store my machine learning notes.



\## 4. What is Semantic Search?



Semantic search finds information based on the meaning of a question instead of matching only exact keywords.



Example:



Question: How do computers learn?



The search can retrieve information about machine learning even when the exact words are different.



\## 5. What is a Retriever?



A retriever searches a document collection and returns the most relevant documents for a given question.



In LangChain, I created a retriever using:



`store.as\_retriever()`



\## 6. What is k?



k represents the maximum number of document chunks requested from a search.



My experiments:



\- k=2: Returned 2 results.

\- k=6: Returned 2 results.

\- MMR k=4: Returned 2 results.



The database contained only two chunks, so it could not return more than two results.



\## 7. What is MMR?



MMR stands for Maximum Marginal Relevance.



It tries to select results that are both relevant to the question and diverse from one another.



\## 8. Practical Implementation



\- Installed langchain-chroma.

\- Created a persistent Chroma database.

\- Loaded PDF and TXT documents.

\- Split documents into chunks.

\- Generated embeddings using Hugging Face.

\- Stored document embeddings in Chroma.

\- Implemented build\_index().

\- Implemented get\_retriever().

\- Tested retrieval using five questions.



\## 9. Five-Question Retrieval Test



| Question | Result |

|---|---|

| What is machine learning? | Relevant |

| How do computers learn from data? | Relevant |

| What is supervised learning? | Relevant |

| What is unsupervised learning? | Relevant |

| What is reinforcement learning? | Relevant |



Observed relevance: 5/5.



Note: The PDF and TXT files contain duplicate notes, so the returned results were very similar.



\## 10. Key Learning



Today I learned how vector databases store document embeddings and how retrievers find relevant information using semantic search.



I also learned how to use Chroma persistence so that documents do not need to be indexed again every time the application runs.



\## 11. Files Created or Updated



\- studybuddy/kb.py

\- test\_vectorstore.py

\- test\_retriever.py

\- daily/day10.md

\- .gitignore



\## Conclusion



Successfully implemented a Chroma vector store and retriever for the StudyBuddy AI project.

