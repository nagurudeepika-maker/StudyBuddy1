
from studybuddy.chains import make_quiz

result = make_quiz("Python basics")

print("\nTOPIC:", result.topic)
print("\n----- PYTHON QUIZ -----")

for i, question in enumerate(result.questions, start=1):
    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index}. {option}")

    print("Correct answer index:", question.correct_index)
