
import os

from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    TextLoader
)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


# Set user agent for web loading
os.environ.setdefault("USER_AGENT", "StudyBuddy-Day8/1.0")


# 1. LOAD PDF
print("\n--- PDF LOADING ---")

pdf_pages = PyPDFLoader("data/Java_Fundamentals.pdf").load()

print("PDF documents:", len(pdf_pages))
print("PDF metadata:", pdf_pages[0].metadata)


# 2. LOAD WEB PAGE
print("\n--- WEB PAGE LOADING ---")

web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
).load()

print("Web documents:", len(web_docs))
print("Web metadata:", web_docs[0].metadata)


# 3. LOAD TEXT FILE
print("\n--- TEXT FILE LOADING ---")

text_docs = TextLoader(
    "data/Java_Notes.txt",
    encoding="utf-8"
).load()

print("Text documents:", len(text_docs))
print("Text metadata:", text_docs[0].metadata)


# 4. CREATE SUMMARY CHAIN
prompt = ChatPromptTemplate.from_template(
    "Summarise the following content for a beginner "
    "in 5 useful bullet points:\n\n{text}"
)

summarise = prompt | get_llm() | StrOutputParser()


# 5. STUFF SUMMARISATION
print("\n--- STUFF SUMMARY ---")

web_summary = summarise.invoke({
    "text": web_docs[0].page_content[:8000]
})

print(web_summary)


# 6. MAP-REDUCE SUMMARISATION
print("\n--- MAP-REDUCE SUMMARY ---")

# Use only the first 5 PDF pages for practice
selected_pages = pdf_pages[:5]

page_summaries = []

# MAP: Summarise each page separately
for page in selected_pages:
    if page.page_content.strip():
        summary = summarise.invoke({
            "text": page.page_content
        })
        page_summaries.append(summary)

# REDUCE: Combine the page summaries
final_pdf_summary = summarise.invoke({
    "text": "\n\n".join(page_summaries)
})

print(final_pdf_summary)

print("\nDay 8 practice completed!")
