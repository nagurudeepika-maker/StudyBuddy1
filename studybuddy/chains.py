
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



# DAY 8: Document summarization
summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following notes in 5 simple bullet points. "
    "Use beginner-friendly language.\n\n{text}"
)

summarise_chain = summarise_prompt | llm | StrOutputParser()

# DAY 8: Map-Reduce summarization

from langchain_text_splitters import RecursiveCharacterTextSplitter

# Map: Summarize each small chunk
map_prompt = ChatPromptTemplate.from_template(
    "Summarize this part of the document in simple words:\n\n{text}"
)

map_chain = map_prompt | llm | StrOutputParser()

# Reduce: Combine all small summaries
reduce_prompt = ChatPromptTemplate.from_template(
    "Combine these summaries into one clear summary "
    "using simple bullet points:\n\n{text}"
)

reduce_chain = reduce_prompt | llm | StrOutputParser()


def map_reduce_summary(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    summaries = map_chain.batch(
        [{"text": chunk.page_content} for chunk in chunks]
    )

    final_summary = reduce_chain.invoke({
        "text": "\n\n".join(summaries)
    })

    return final_summary
