
# Day 4 – Prompt Templates and First Chain

## What I learned
- Prompt templates using {topic} and {level}.
- LCEL pipeline: prompt | model | parser.
- StrOutputParser converts model output into text.
- Created explain_chain to explain topics.
- Created study_chain to generate 3 revision points.
- Used .batch() to process multiple topics.

## Workflow vs Agent
A workflow follows a fixed sequence of steps defined by the developer, whereas an agent can decide dynamically which steps or tools to use.

## Practical work
- Explained Embeddings.
- Generated revision points for Temperature.
- Tested Tokens, Temperature and Context Window using batch processing.

## Project files
- studybuddy/chains.py
- studybuddy/test_chains.py
- daily/day04.md
