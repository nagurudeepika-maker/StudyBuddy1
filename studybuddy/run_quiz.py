
from studybuddy.chains import make_quiz

result = make_quiz("Python basics")
score = 0

print("\nQUIZ:", result.topic)

for i, q in enumerate(result.questions, start=1):
    print(f"\nQ{i}. {q.question}")

    for index, option in enumerate(q.options):
        print(f"{index}. {option}")

    while True:
        try:
            answer = int(input("Enter option number (0-3): "))
            if 0 <= answer <= 3:
                break
            print("Enter a number from 0 to 3.")
        except ValueError:
            print("Please enter a valid number.")

    if answer == q.correct_index:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")
        print("Correct answer:", q.options[q.correct_index])

print("\n----- QUIZ RESULT -----")
print("Your score:", score, "/", len(result.questions))
