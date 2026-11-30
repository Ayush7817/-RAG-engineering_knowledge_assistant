from engineering_knowledge_assistant.utils.llm import (load_llm)
from langchain_core.prompts import ChatPromptTemplate

rag_prompt = ChatPromptTemplate.from_template(
    """
You are a documentation assistant.

Answer the question using the provided context.

Use information from the context to create a complete answer.

If the answer is completely absent from the context,
then say the information is not available.

Context:
{context}

Question:
{question}
"""
)

def generate_answer(user_query: str,context: str):
    
    llm = load_llm()

    chain = rag_prompt | llm

    response = chain.invoke(
        {
            "question": user_query,
            "context": context,
        }
    )

    return response.content