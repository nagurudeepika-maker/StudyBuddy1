
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from llm import get_llm

from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()

# DAY 4: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "Explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()

# DAY 4: Revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short revision points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)

# DAY 5: Flashcard generator
def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly five beginner-friendly flashcards about {topic}."
    )

    return result


# DAY 5: Quiz generator
def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"Create exactly three beginner-friendly multiple-choice "
        f"questions about {topic}. Each question must have four "
        f"options and one correct answer. Use correct_index from 0 to 3."
    )

    return result
