import numpy as np
from sentence_transformers import SentenceTransformer
from data_loader import load_dataset

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings():

    # Load student FAQ dataset
    df = load_dataset()

    # Extract questions
    questions = df["question"].tolist()

    # Generate normalized embeddings
    embeddings = model.encode(
        questions,
        normalize_embeddings=True
    )

    embeddings = np.array(embeddings).astype("float32")

    print("Embeddings generated successfully!")
    print("Total questions:", len(questions))
    print("Embedding dimensions:", embeddings.shape)

    return embeddings


if __name__ == "__main__":

    generate_embeddings()