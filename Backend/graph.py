from chains import difficulty_mcq_chain
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

def study_graph(state: dict):
    docs = state["vectorstore"].similarity_search(
        "important topics",
        k=4
    )
    content = "\n".join([d.page_content for d in docs])
    mode = state.get("mode")

    if not os.getenv("OPENAI_API_KEY"):
        return {
            "answer": "⚠️ Tutor has not configured an OpenAI API key."
        }

    if mode == "mcq":
        mcqs = difficulty_mcq_chain.invoke({
            "content": content,
            "difficulty": state.get("difficulty", "medium")
        })
        return {"answer": mcqs}

    if mode == "summary":
        summary = llm.invoke(
            f"Summarize the following content for quick revision:\n\n{content}"
        )
        return {"answer": summary.content}

    if mode == "important":
        questions = llm.invoke(
            f"Generate 8 important exam-oriented questions from the content:\n\n{content}"
        )
        return {"answer": questions.content}

    return {"answer": "Unsupported mode"}