from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3
)

# ---------- Difficulty-based MCQ generation ----------
difficulty_mcq_prompt = ChatPromptTemplate.from_template(
    """
    You are an exam paper setter.

    Generate 5 {difficulty} multiple-choice questions from the content below.

    Rules:
    - Each question must have 4 options (A, B, C, D)
    - Clearly mention the correct answer
    - Keep questions strictly based on the content

    CONTENT:
    {content}
    """
)

difficulty_mcq_chain = (
    difficulty_mcq_prompt
    | llm
    | StrOutputParser()
)