
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


# Get retriever
retriever = get_retriever()


# RAG prompt
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are StudyBuddy, a helpful study assistant.

        Answer ONLY using the provided context.

        Rules:
        1. Do not use outside knowledge.
        2. If the answer is not available, say:
           "I don't know from these notes."
        3. Explain in simple language.
        4. Mention the source file and page number.

        Context:
        {context}
        """
    ),
    ("human", "{question}")
])


# Format retrieved documents
def format_docs(docs):
    return "\n\n".join(
        f"[Source: {d.metadata.get('source', 'Unknown')} "
        f"| Page: {d.metadata.get('page', 'Unknown')}]\n"
        f"{d.page_content}"
        for d in docs
    )


# Retrieve sources separately
def get_sources(question):

    docs = retriever.invoke(question)

    sources = []

    for doc in docs:

        source = {
            "file": doc.metadata.get("source", "Unknown"),
            "page": doc.metadata.get("page", "Unknown")
        }

        if source not in sources:
            sources.append(source)

    return sources


# Build RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


# Test RAG
if __name__ == "__main__":

    question = input("Ask StudyBuddy: ")

    answer = rag_chain.invoke(question)

    print("\nStudyBuddy Answer:")
    print(answer)

    print("\nSources:")

    for source in get_sources(question):
        print(source)
