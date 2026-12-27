# 📚 StudyBuddy – AI-Powered Study Assistant

StudyBuddy is an AI-powered study assistant developed using Python, LangChain, Groq and Streamlit. It helps students understand concepts, revise topics and practice through flashcards using an interactive web application.

## 🚀 Features

### 💬 1. AI Chat
- Ask questions related to your studies.
- Get AI-generated responses.
- Maintains conversation history during the session.

### 📖 2. Explain Mode
- Enter any topic you want to learn.
- Get simple explanations suitable for college-level learners.
- Generates three short revision points.

### 🃏 3. Flashcards Mode
- Generate five flashcards for any selected topic.
- Each flashcard contains a question and answer.
- Expandable flashcards for easy revision.

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- Groq LLM
- Pydantic
- Python-dotenv

## 📂 Project Structure

```text
IDC-Day02-LLM/
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   ├── chains.py
│   └── schemas.py
│
├── daily/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd IDC-Day02-LLM
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project directory and add your Groq API key:

```text
GROQ_API_KEY=*******************************
```

### 7. Run the Application

```bash
streamlit run app.py
```

StudyBuddy will open in your web browser.

## 🎯 Project Objective

The objective of StudyBuddy is to make learning easier and more interactive by combining AI-powered conversations, topic explanations and flashcard-based revision in a single application.

## 📌 Project Version

**StudyBuddy v0.1**

## 📅 Challenge

Developed as part of the **14 Days AI Agent Challenge** organized by Indian Data Club and Codebasics.

## 👩‍💻 About

This project represents my learning journey in Python, Large Language Models (LLMs), LangChain, prompt engineering and building AI-powered applications.
