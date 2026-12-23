
import time
from llm import get_llm

llm = get_llm()

prompts = [
    "What is generative AI? Answer in two sentences.",
    "Explain Python loops with a simple example.",
    "What is the difference between AI and machine learning? Answer simply."
]

for i, prompt in enumerate(prompts, 1):
    print(f"\nPrompt {i}: {prompt}")

    start = time.time()
    response = llm.invoke(prompt)
    end = time.time()

    print("Answer:", response.content)
    print("Time:", round(end - start, 2), "seconds")
