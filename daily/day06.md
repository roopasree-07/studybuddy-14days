
# Day 6 - A Chatbot That Remembers

## What I Learned

1. LLMs are stateless and do not automatically remember previous calls.
2. Chat history stores previous user and AI messages.
3. Conversation history is sent with every new request.
4. Longer history consumes more tokens.
5. Context window is the maximum information an LLM can process.
6. Trimming helps remove older messages.
7. System messages define the chatbot's personality.

## Challenge Completed

- Built a terminal chatbot using LangChain.
- Tested conversation memory by sharing my name and exam date.
- Asked unrelated questions between conversations.
- Compared memory before and after trimming.
- Observed how older messages are removed.

## Project Task

Created studybuddy/chat.py.

Implemented:
- StudyBuddy system persona.
- chat(history, user_text) function.
- HumanMessage and AI response handling.
- Conversation history management.
- History trimming using MAX_HISTORY.

## Observations

### Before Trimming
StudyBuddy remembered my name and exam date because the complete conversation history was available.

### After Trimming
StudyBuddy could forget older information because only recent messages were retained.

## Key Takeaway

LLMs do not automatically remember previous conversations.
Chat applications maintain conversational memory by storing
and sending conversation history with every new request.

## Tools Used

- Python
- LangChain
- Groq
- VS Code
- GitHub
