
# Day 10 - Vector Stores and Retrievers

## What I Learned

1. Understanding vector stores and vector databases.
2. How embeddings convert text into numerical representations.
3. Semantic search and how it finds information based on meaning.
4. How retrievers return relevant document chunks.
5. Understanding the role of k in search results.
6. Difference between similarity search and MMR.
7. Saving and loading vector indexes.

## Implementation

- Created a local vector knowledge base using LangChain.
- Used HuggingFace embeddings.
- Split documents into smaller chunks.
- Implemented build_index().
- Implemented get_retriever().
- Saved the vector index locally.
- Loaded the existing index to avoid repeated embedding.

## Five Questions Tested

| Question | Source | Page | Correct? |
|---|---|---|---|
| What is artificial intelligence? | | | |
| How does machine learning work? | | | |
| How are large language models trained? | | | |
| What are embeddings? | | | |
| What is generative AI used for? | | | |

## Search Comparison

### k=2
Retrieved two relevant chunks with more focused results.

### k=6
Retrieved more chunks and provided additional information.

### Similarity Search
Retrieved chunks based on semantic similarity.

### MMR Search
Retrieved relevant chunks while reducing repetitive results.

## What I Understood

Semantic search helps applications retrieve information based on
the meaning of a question rather than depending only on exact keywords.

Vector stores make it possible to build searchable knowledge bases
for document-based AI applications.

## Day 10 Status

- [x] Vector store created
- [x] Documents indexed
- [x] Five questions tested
- [x] k=2 and k=6 compared
- [x] Similarity and MMR compared
- [ ] GitHub updated
