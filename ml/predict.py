
import joblib

from ml.pdf_reader import extract_text
from extraction import extract_information


MODEL_PATH = "models/document_classifier.pkl"


def predict_document(pdf_path):

    model = joblib.load(MODEL_PATH)

    text = extract_text(pdf_path)

    if not text.strip():
        raise ValueError("No readable text found in PDF")

    probabilities = model.predict_proba([text])[0]

    classes = model.classes_

    best_index = probabilities.argmax()

    category = classes[best_index]

    confidence = probabilities[best_index] * 100

    extracted_data = extract_information(category, text)

    return {
        "category": category,
        "confidence": round(confidence, 2),
        "extracted_information": extracted_data
    }
