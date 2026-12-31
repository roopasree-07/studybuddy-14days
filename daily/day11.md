
# Day 11 - Build a RAG Chatbot With Sources

## What I Learned

Today I learned about Retrieval-Augmented Generation (RAG).

Topics covered:
- Closed-book vs Open-book LLMs
- Retrieval-Augmented Generation
- Retrieve, Augment and Generate
- Grounding LLM responses
- Showing document sources
- Handling questions outside the available context

## What I Built

Created `studybuddy/rag.py` with a RAG chain.

The implementation connects:
- Document Retriever
- Chat Prompt Template
- LLM
- String Output Parser

## How StudyBuddy Works

1. Retrieves relevant chunks from documents.
2. Adds the retrieved content to the prompt.
3. Generates an answer using the LLM.
4. Includes source information when available.
5. Responds when information is not found in the notes.

## Project Update

Added an Ask My Notes mode to the StudyBuddy application.

This is the StudyBuddy v0.2 update.

## Testing

Tested five questions that were covered in the documents and two questions outside the available context.

Checked the generated answers and source information.

## Key Learning

RAG helps AI applications provide more context-based answers by retrieving relevant information from external documents before generating a response.
