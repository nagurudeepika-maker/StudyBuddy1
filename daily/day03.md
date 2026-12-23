
# Day 3 – Open and Closed Models Comparison

## Models Tested
1. Groq Large – openai/gpt-oss-120b
2. Groq Small – openai/gpt-oss-20b
3. Local Ollama – llama3.2

## Speed Comparison

| Prompt | Groq 120B | Groq 20B | Ollama |
|---|---:|---:|---:|
| Generative AI | 10.35s | 0.83s | 10.30s |
| Python loops | 64.82s | 1.44s | 74.57s |
| AI vs ML | 12.63s | 0.31s | 11.87s |
| Average | 29.27s | 0.86s | 32.25s |

## Quality Scores (1–5)

| Prompt | Groq 120B | Groq 20B | Ollama |
|---|---:|---:|---:|
| Generative AI | 5 | 5 | 5 |
| Python loops | 3 | 5 | 3 |
| AI vs ML | 5 | 5 | 5 |

## Observations
- Groq 20B was the fastest in my tests.
- Groq 120B and Ollama took longer.
- Groq 20B provided a detailed Python loops explanation.
- Ollama runs locally on my computer.
- Model speed and quality can vary depending on prompts and system conditions.

## Learning
I learned how to connect Groq and Ollama using LangChain and switch between models using an environment variable.
