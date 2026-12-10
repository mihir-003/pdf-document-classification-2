
import os
import shutil
import uuid

from fastapi import APIRouter, UploadFile, File, HTTPException

from ml.predict import predict_document


router = APIRouter()

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/predict")
async def predict_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_path = os.path.join(
        UPLOAD_FOLDER,
        f"{uuid.uuid4()}.pdf"
    )

    try:

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        result = predict_document(file_path)

        return {
            "success": True,
            "filename": file.filename,
            "category": result["category"],
            "confidence": result["confidence"],
            "extracted_information": result["extracted_information"]
        }

    except FileNotFoundError:
        raise HTTPException(
            status_code=503,
            detail="Trained model not found. Train the model first."
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        if os.path.exists(file_path):
            os.remove(file_path)
