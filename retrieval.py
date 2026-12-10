import faiss
import pickle
import numpy as np

from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS database
index = faiss.read_index("student_faq.index")

# Load stored FAQ documents
with open("student_documents.pkl", "rb") as file:
    documents = pickle.load(file)


def retrieve_information(query, top_k=3):

    # Convert user question into an embedding
    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    query_embedding = np.array(
        query_embedding
    ).astype("float32")

    # Search relevant documents
    scores, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx != -1 and score >= 0.60:

            results.append({
                "content": documents[idx],
                "score": float(score)
            })

    return results


if __name__ == "__main__":

    question = input("Ask a student-related question: ")

    results = retrieve_information(question)

    print("\nRelevant information:\n")

    if results:

        for result in results:

            print("Answer:", result["content"])
            print("Similarity:", round(result["score"], 3))
            print("-----------------------------")

    else:

        print("No relevant information found.")