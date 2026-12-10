
import os
import pandas as pd

from ml.pdf_reader import extract_text


DATASET_PATH = "dataset"
OUTPUT_PATH = "data/documents.csv"


def prepare_dataset():

    documents = []

    for category in os.listdir(DATASET_PATH):

        category_path = os.path.join(DATASET_PATH, category)

        if not os.path.isdir(category_path):
            continue

        for filename in os.listdir(category_path):

            if filename.lower().endswith(".pdf"):

                pdf_path = os.path.join(category_path, filename)

                text = extract_text(pdf_path)

                if text.strip():

                    documents.append({
                        "filename": filename,
                        "text": text,
                        "category": category
                    })

    df = pd.DataFrame(documents)

    os.makedirs("data", exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    print("Dataset created successfully")
    print("Total documents:", len(df))
    print(df["category"].value_counts())


if __name__ == "__main__":
    prepare_dataset()
