
from studybuddy.chains import make_flashcards

result = make_flashcards("Python basics")

print("\nTOPIC:", result.topic)
print("\n----- FLASHCARDS -----")

for i, card in enumerate(result.cards, start=1):
    print(f"\nFlashcard {i}")
    print("Q:", card.question)
    print("A:", card.answer)
