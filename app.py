import streamlit as st
from langchain_core.messages import SystemMessage
from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards, summarise_chain
from studybuddy.loaders import load_all
from studybuddy.rag import rag_chain, get_sources

# Page settings
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="centered"
)

st.title("📚 StudyBuddy")
st.write("Your AI-powered learning assistant!")

# Store chat history
if "history" not in st.session_state:
    st.session_state.history = [
        SystemMessage(
            content="You are StudyBuddy, a friendly study helper. "
                    "Encourage learners and ask a small question "
                    "at the end of explanations."
        )
    ]

if "mode" not in st.session_state:
    st.session_state.mode = "Chat"

# Sidebar
st.sidebar.title("Study Modes")

mode = st.sidebar.radio(
    "Choose a mode:",
    ["Chat", "Explain", "Flashcards", "Summarise Notes", "Ask my notes"]
)

# Topic input
topic = st.text_input("Enter your topic")

# Chat mode
if mode == "Chat":
    st.subheader("Chat with StudyBuddy")

    for message in st.session_state.history:
        if message.type == "human":
            with st.chat_message("user"):
                st.write(message.content)
        elif message.type == "ai":
            with st.chat_message("assistant"):
                st.write(message.content)

    user_text = st.chat_input("Ask me anything...")

    if user_text:
        with st.chat_message("user"):
            st.write(user_text)

        with st.spinner("Thinking..."):
            reply, updated_history = chat(
                st.session_state.history,
                user_text
            )

        st.session_state.history = updated_history

        with st.chat_message("assistant"):
            st.write(reply)

# Explain mode
elif mode == "Explain":
    st.subheader("Learn a Topic")

    if st.button("Explain Topic"):
        if topic.strip():
            with st.spinner("Preparing explanation..."):
                result = study_chain.invoke({
                    "topic": topic,
                    "level": "beginner"
                })

            st.write(result)
        else:
            st.warning("Please enter a topic.")

# Flashcards mode
elif mode == "Flashcards":
    st.subheader("Practice with Flashcards")

    if st.button("Generate Flashcards"):
        if topic.strip():
            with st.spinner("Creating flashcards..."):
                result = make_flashcards(topic)

            st.success(f"Flashcards about {result.topic}")

            for i, card in enumerate(result.cards, start=1):
                with st.expander(f"Card {i}: {card.question}"):
                    st.write(card.answer)
        else:
            st.warning("Please enter a topic.")

# Summarise notes mode
elif mode == "Summarise Notes":
    st.subheader("Summarise My Notes")

    if st.button("Summarise My Notes"):
        with st.spinner("Loading and summarising your notes..."):
            docs = load_all("data")

            if docs:
                text = "\n\n".join(
                    doc.page_content for doc in docs
                )

                summary = summarise_chain.invoke({
                    "text": text[:8000]
                })

                st.success("Summary generated successfully!")
                st.write(summary)

            else:
                st.warning(
                    "No PDF or TXT documents found in data folder."
                )

# RAG mode
elif mode == "Ask my notes":
    st.subheader("📖 Ask questions from your notes")

    question = st.text_input(
        "Enter your question:",
        key="rag_question"
    )

    if st.button("Get Answer"):
        if question.strip():
            with st.spinner("Searching your notes..."):
                answer = rag_chain.invoke(question)
                sources = get_sources(question)

            st.markdown("### Answer")
            st.write(answer)

            with st.expander("📚 View sources"):
                if sources:
                    for source in sources:
                        st.write(f"📄 File: {source['file']}")
                        st.write(f"📃 Page: {source['page']}")
                else:
                    st.write("No sources found.")

        else:
            st.warning("Please enter a question.")
