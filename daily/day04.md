
# Day 4 - Prompt Templates and Your First Chain

## What I Built

Today, I built my first AI workflow using LangChain.

### 1. Explain Chain
- Created reusable prompt templates using ChatPromptTemplate.
- Used placeholders like {topic} and {level}.
- Connected the prompt with an LLM using LCEL.
- Used StrOutputParser to get plain-text output.

### 2. Study Chain
- Connected two AI steps into one workflow.
- First, generated a topic explanation.
- Then, converted the explanation into three revision points.

### 3. Batch Processing
- Used .batch() to process three topics.
- Tested tokens, temperature and context window.

## Key Learning

A workflow follows predefined steps designed by the developer, whereas an agent can decide which steps or tools to use to accomplish a task.

## Files Added
- studybuddy/chains.py
- daily/day04.md
