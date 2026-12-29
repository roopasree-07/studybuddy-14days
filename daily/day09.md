
# Day 9 - Text Chunking and Embeddings

## What I Learned

1. Why large documents are divided into smaller chunks.
2. How RecursiveCharacterTextSplitter works.
3. The difference between chunk size and chunk overlap.
4. What embeddings are and how text is converted into numerical vectors.
5. How Hugging Face embedding models work.
6. How cosine similarity measures the similarity between two sentences.

## Practical Tasks Completed

### 1. Text Chunking

Experimented with three different chunk sizes:

- 300 characters
- 1000 characters
- 2000 characters

Compared the number of chunks and checked sentence boundaries.

### 2. Embeddings

Used the model:

sentence-transformers/all-MiniLM-L6-v2

Converted six sentences into numerical embeddings.

### 3. Cosine Similarity

Calculated similarity scores for all 15 sentence pairs using NumPy.

Observed how related and unrelated sentences produce different similarity scores.

## StudyBuddy Project Update

Created:

studybuddy/kb.py

Implemented:

- split_docs(docs)
- get_embeddings()

Used RecursiveCharacterTextSplitter with:

- Chunk size: 1000
- Chunk overlap: 200

Used Hugging Face for local embeddings.

## My Configuration

Chunk size: 1000

Chunk overlap: 200

Embedding model: all-MiniLM-L6-v2

## Why I Chose 1000

I selected 1000 characters as a starting point because it provides a reasonable balance between retaining context and creating manageable chunks.

## Key Takeaway

Today I learned how documents are prepared for semantic search by splitting text into chunks and converting those chunks into numerical embeddings.

This is an important foundation for building Retrieval-Augmented Generation (RAG) applications.

## Next Step

Use these chunks and embeddings to build a searchable knowledge base for StudyBuddy.
