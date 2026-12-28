
import streamlit as st

from studybuddy.llm import get_llm
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_chain
)
from studybuddy.loaders import load_all


# Page configuration
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚"
)


# Title
st.title("StudyBuddy 📚")
st.write("Your personal AI study assistant")


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "summary" not in st.session_state:
    st.session_state.summary = None


# Sidebar
st.sidebar.title("Study Modes")

topic = st.sidebar.text_input("Enter a topic")


# Explain button
if st.sidebar.button("Explain"):
    if topic:
        try:
            with st.spinner("Preparing explanation..."):
                result = study_chain.invoke({
                    "level": "college",
                    "topic": topic
                })

            st.session_state.explanation = result
            st.session_state.flashcards = None
            st.session_state.summary = None

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.sidebar.warning("Please enter a topic.")


# Flashcards button
if st.sidebar.button("Flashcards"):
    if topic:
        try:
            with st.spinner("Generating flashcards..."):
                result = make_flashcards(topic)

            st.session_state.flashcards = result
            st.session_state.explanation = None
            st.session_state.summary = None

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.sidebar.warning("Please enter a topic.")


# Day 8 - Summarise My Notes
st.sidebar.divider()
st.sidebar.subheader("Document Summarisation")

if st.sidebar.button("Summarise my notes"):
    try:
        with st.spinner("Loading and summarising your notes..."):

            # Load PDF and TXT documents
            documents = load_all("data")

            # Combine document text
            all_text = "\n\n".join(
                doc.page_content
                for doc in documents
                if doc.page_content.strip()
            )

            if all_text:
                # Generate summary
                result = summarise_chain().invoke({
                    "text": all_text[:12000]
                })

                st.session_state.summary = result
                st.session_state.explanation = None
                st.session_state.flashcards = None

            else:
                st.warning("No PDF or TXT documents found in data folder.")

    except Exception as e:
        st.error(f"Error: {e}")


# Display explanation
if st.session_state.explanation:
    st.subheader("📖 Explanation")
    st.write(st.session_state.explanation)


# Display flashcards
if st.session_state.flashcards:
    st.subheader("🃏 Flashcards")

    cards = st.session_state.flashcards

    st.write("Topic:", cards.topic)

    for i, card in enumerate(cards.cards, start=1):
        with st.expander(f"Flashcard {i}: {card.question}"):
            st.write("Answer:", card.answer)


# Display summary
if st.session_state.summary:
    st.subheader("📝 Notes Summary")
    st.write(st.session_state.summary)


# Chat history
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])


# Chat input
if prompt := st.chat_input("Ask me anything you are studying"):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.chat_message("user").write(prompt)

    SYSTEM = {
        "role": "system",
        "content": "You are StudyBuddy, a friendly study helper."
    }

    try:
        with st.spinner("Thinking..."):
            reply = get_llm().invoke(
                [SYSTEM] + st.session_state.messages
            ).content

        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

        st.chat_message("assistant").write(reply)

    except Exception as e:
        st.error(f"Error: {e}")
