# Day 7 – Building a Streamlit Web App for StudyBuddy

## 📚 What I Learned

1. Introduction to Streamlit and building interactive web applications using Python.
2. How to use `st.chat_input()` to accept user messages.
3. How to use `st.chat_message()` to display chat conversations.
4. How to use `st.session_state` to maintain conversation history.
5. How to create a sidebar with different study modes.
6. How to connect LangChain chains with a Streamlit application.
7. How to keep API keys secure using environment variables.

## 🛠️ What I Built

I developed a web application for my **StudyBuddy AI Study Assistant** project using Streamlit.

### Features Implemented

**1. AI Chat**
- Allows users to ask study-related questions.
- Generates AI-powered responses.
- Maintains conversation history during the session.

**2. Explain Mode**
- Allows users to enter a topic.
- Generates a simple college-level explanation.
- Provides three short revision points.

**3. Flashcards Mode**
- Generates five AI-powered flashcards for a selected topic.
- Displays questions and answers using expandable sections.

## 💻 Technologies Used

- Python
- Streamlit
- LangChain
- Groq LLM
- Pydantic
- Python-dotenv

## ▶️ How to Run

```bash
streamlit run app.py
```

## 🎯 Key Takeaway

Today I learned how to convert a Python-based AI project into an interactive web application using Streamlit. I also understood how chat interfaces, session state, sidebars and LangChain workflows work together.

## 🚀 Project Progress

**StudyBuddy – AI-Powered Study Assistant**

Version: v0.1

Developed as part of the 14 Days AI Agent Challenge by Indian Data Club and Codebasics.
