# Day 9 – Text Splitting and Embeddings

**Date:** 29 December 2026

## 1. What I Learned

- Why documents are divided into smaller chunks.
- RecursiveCharacterTextSplitter.
- Chunk size and chunk overlap.
- Embeddings and semantic similarity.
- Cosine similarity.
- Hugging Face local embeddings.

## 2. Chunking Experiment

I tested three different chunk sizes.

| Chunk size | Number of chunks |
|---|---:|
| 300 | 7 |
| 1000 | 2 |
| 2000 | 2 |

**Observation:**
- Smaller chunks generate more chunks.
- Larger chunks generate fewer chunks.
- My data folder contains PDF and text versions of similar notes, which produced repeated content.

**Selected configuration:**
- Chunk size: 1000
- Chunk overlap: 200

Reason: It provides a reasonable balance between context and manageable chunk sizes. I will validate retrieval quality in later experiments.

## 3. Embeddings Experiment

Model used: `sentence-transformers/all-MiniLM-L6-v2`

I converted six sentences into numerical embeddings and calculated cosine similarity for all 15 pairs.

### Important similarity results

| Sentence pair | Score |
|---|---:|
| ML + ML predictions | 0.7953 |
| ML + AI patterns | 0.5859 |
| ML + Cricket | 0.0670 |
| ML + Weather | -0.0089 |
| Cricket + Pizza | 0.3703 |

**Observation:**

Related machine learning sentences received higher similarity scores than most unrelated sentences.

Surprising pair: Cricket and pizza received a similarity score of 0.3703 even though they discuss different subjects.

## 4. Project Development

Created `studybuddy/kb.py` with:

- `split_docs(docs)`
- `get_embeddings()`

## 5. Technologies Used

- Python
- LangChain
- Hugging Face
- NumPy
- Sentence Transformers

## 6. Conclusion

Today I learned how to split documents into smaller chunks and convert text into embeddings. I also learned how cosine similarity helps compare the meaning of sentences.

These concepts are important for building Retrieval-Augmented Generation (RAG) applications.