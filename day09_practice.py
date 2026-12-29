
import numpy as np
from itertools import combinations
from langchain_huggingface import HuggingFaceEmbeddings

# Six sample sentences
sentences = [
    "Java supports object-oriented programming.",
    "Inheritance allows code reuse in Java.",
    "Polymorphism is an important OOP concept.",
    "Cricket is a popular sport.",
    "Plants need sunlight to grow.",
    "The stock market changes every day."
]

# Load embedding model
emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Convert sentences into vectors
vectors = emb.embed_documents(sentences)

print("\nTotal embeddings:", len(vectors))
print("Vector dimensions:", len(vectors[0]))


# Calculate cosine similarity
def cosine(x, y):

    x = np.array(x)
    y = np.array(y)

    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )


# Compare every possible pair
print("\n===== SIMILARITY RESULTS =====")

for (i, sentence1), (j, sentence2) in combinations(
    enumerate(sentences), 2
):

    score = cosine(vectors[i], vectors[j])

    print("\nSentence", i + 1, "and Sentence", j + 1)
    print("Similarity:", round(float(score), 4))
    print(sentence1)
    print(sentence2)
