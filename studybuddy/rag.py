
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


# Get the document retriever
retriever = get_retriever()


# Prompt for answering from documents
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are StudyBuddy, a helpful study assistant.

        Answer the question using ONLY the provided context.

        Rules:
        1. Do not use outside knowledge.
        2. If the answer is not available in the context,
           say "I don't know from these notes."
        3. Give a simple and clear explanation.
        4. Mention the source file and page number
           when available.

        Context:
        {context}
        """
    ),
    ("human", "{question}")
])


# Convert retrieved documents into readable text
def format_docs(docs):
    return "\n\n".join(
        f"[Source: {d.metadata.get('source', 'Unknown')} "
        f"| Page: {d.metadata.get('page', 'Unknown')}]\n"
        f"{d.page_content}"
        for d in docs
    )


# Build the RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


# Test the RAG chatbot
if __name__ == "__main__":
    question = input("Ask StudyBuddy: ")

    answer = rag_chain.invoke(question)

    print("\nStudyBuddy Answer:")
    print(answer)
