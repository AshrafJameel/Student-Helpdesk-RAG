import pandas as pd
import os

def load_dataset():

    file_path = os.path.join("dataset", "student_faq.csv")

    if not os.path.exists(file_path):
        raise FileNotFoundError("Student FAQ dataset not found!")

    df = pd.read_csv(file_path)

    required_columns = ["question", "answer"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    df = df.dropna(subset=["question", "answer"])

    df["question"] = df["question"].astype(str).str.strip()
    df["answer"] = df["answer"].astype(str).str.strip()

    df = df.drop_duplicates(subset=["question"])

    return df


if __name__ == "__main__":

    data = load_dataset()

    print("Student FAQ Dataset Loaded Successfully!")
    print("-----------------------------------------")

    print(data)

    print("\nTotal FAQ Records:", len(data))