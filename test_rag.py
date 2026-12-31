
from studybuddy.rag import rag_chain

questions = [
    # Five questions covered by our notes
    "What is machine learning?",
    "How do computers learn from data?",
    "What is supervised learning?",
    "What is unsupervised learning?",
    "What is reinforcement learning?",

    # Two questions not covered by our notes
    "What is quantum computing?",
    "What is the capital of Japan?"
]

for i, question in enumerate(questions, start=1):

    print("\n" + "=" * 60)
    print(f"QUESTION {i}: {question}")

    answer = rag_chain.invoke(question)

    print("\nSTUDYBUDDY ANSWER:")
    print(answer)

    print("=" * 60)
