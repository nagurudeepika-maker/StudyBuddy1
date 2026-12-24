from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from llm import get_llm

llm = get_llm()

# Chain 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "Explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()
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