
import streamlit as st

from studybuddy.loaders import load_all
from studybuddy.chains import summarise_chain
from studybuddy.rag import rag_chain


# Page configuration
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

# Main heading
st.title("📚 StudyBuddy")
st.write("Your personal AI-powered study assistant.")

st.divider()

# Sidebar
st.sidebar.title("StudyBuddy")

mode = st.sidebar.radio(
    "Choose your mode",
    [
        "Summarise Documents",
        "Ask My Notes"
    ]
)


# ---------------------------------
# SUMMARISE DOCUMENTS
# ---------------------------------

if mode == "Summarise Documents":

    st.header("📄 Summarise Documents")

    st.write(
        "Upload your study documents and "
        "get easy-to-understand summaries."
    )

    uploaded_files = st.file_uploader(
        "Upload your documents",
        type=["pdf", "txt", "docx"],
        accept_multiple_files=True
    )

    if st.button("Generate Summary"):

        if uploaded_files:

            with st.spinner("Summarising your documents..."):

                try:
                    documents = load_all("data")

                    if not documents:
                        st.warning(
                            "No documents found in your data folder."
                        )

                    else:
                        context = "\n\n".join(
                            doc.page_content
                            for doc in documents
                        )

                        summary = summarise_chain.invoke(
                            {"context": context}
                        )

                        st.subheader("📝 Your Summary")
                        st.write(summary)

                except Exception as e:
                    st.error(f"Error: {e}")

        else:
            st.warning("Please upload a document first.")


# ---------------------------------
# ASK MY NOTES - RAG
# ---------------------------------

elif mode == "Ask My Notes":

    st.header("💬 Ask My Notes")

    st.write(
        "Ask questions from your study materials. "
        "StudyBuddy searches your notes before answering."
    )

    question = st.text_input(
        "Enter your question",
        placeholder="Example: What is a transformer?"
    )

    if st.button("Get Answer"):

        if question.strip():

            with st.spinner("Searching your notes..."):

                try:
                    answer = rag_chain.invoke(question)

                    st.subheader("🤖 StudyBuddy Answer")
                    st.write(answer)

                    with st.expander("📚 View Sources"):
                        st.write(
                            "Check the source file and page "
                            "mentioned in the answer."
                        )

                except Exception as e:
                    st.error(f"Error: {e}")

        else:
            st.warning("Please enter a question.")


# Footer
st.divider()

st.caption("StudyBuddy v0.2 | Learn smarter with AI 🚀")
