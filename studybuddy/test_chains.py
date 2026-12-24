from studybuddy.chains import explain_chain, study_chain

# Test 1: Explain a topic
result = explain_chain.invoke({
    "level": "college",
    "topic": "Embeddings"
})

print("EXPLANATION:")
print(result)

# Test 2: Create revision points
result = study_chain.invoke({
    "level": "college",
    "topic": "Temperature in LLMs"
})

print("\nREVISION POINTS:")
print(result)
# Test 3: Batch processing

topics = [
    {"level": "college", "topic": "Tokens in LLMs"},
    {"level": "college", "topic": "Temperature in LLMs"},
    {"level": "college", "topic": "Context window"}
]

results = study_chain.batch(topics)

for result in results:
    print("\nREVISION POINTS:")
    print(result)
    print("-------------------")