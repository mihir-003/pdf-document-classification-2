
import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


DATA_PATH = "data/documents.csv"
MODEL_PATH = "models/document_classifier.pkl"


def train_model():

    df = pd.read_csv(DATA_PATH)

    df = df.dropna(subset=["text", "category"])

    X = df["text"].astype(str)
    y = df["category"]

    if y.nunique() < 2 or y.value_counts().min() < 5:
        raise ValueError(
            "At least 5 documents per category are required "
            "for this initial training setup."
        )

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
            max_features=10000,
            ngram_range=(1, 2),
            stop_words="english"
        )),
        ("classifier", LogisticRegression(
            max_iter=2000
        ))
    ])

    parameters = {
        "classifier__C": [0.1, 1, 10],
        "classifier__class_weight": [None, "balanced"]
    }

    minimum_class_count = y_train.value_counts().min()
    cv_folds = min(5, minimum_class_count)

    grid_search = GridSearchCV(
        pipeline,
        parameters,
        cv=cv_folds,
        scoring="f1_macro",
        n_jobs=-1
    )

    grid_search.fit(X_train, y_train)

    best_model = grid_search.best_estimator_

    predictions = best_model.predict(X_test)

    print("\nBest Parameters:")
    print(grid_search.best_params_)

    print("\nAccuracy:")
    print(accuracy_score(y_test, predictions))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    os.makedirs("models", exist_ok=True)

    joblib.dump(best_model, MODEL_PATH)

    print("\nModel saved successfully!")


if __name__ == "__main__":
    train_model()
