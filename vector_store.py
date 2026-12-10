import faiss
import numpy as np
import pickle
import os

from embeddings import generate_embeddings
from data_loader import load_dataset


def build_vector_database():

    # Load FAQ dataset
    df = load_dataset()

    # Generate question embeddings
    embeddings = generate_embeddings()

    # Convert embeddings to float32
    embeddings = np.array(embeddings).astype("float32")

    # Create FAISS index
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    # Add embeddings
    index.add(embeddings)

    # Save FAISS database
    faiss.write_index(index, "student_faq.index")

    # Save FAQ documents
    documents = (
        df["question"] + " " + df["answer"]
    ).tolist()

    with open("student_documents.pkl", "wb") as file:
        pickle.dump(documents, file)

    print("\nFAISS database created successfully!")
    print("Total vectors stored:", index.ntotal)


if __name__ == "__main__":

    build_vector_database()