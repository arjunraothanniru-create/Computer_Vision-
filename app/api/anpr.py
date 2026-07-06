from fastapi import APIRouter, UploadFile, File
from app.services.detector import detect_plate
from app.services.ocr_service import extract_text
from app.models.response import PlateResponse
import cv2
import os
from app.services.history_services import save_history

router = APIRouter()

@router.post("/detect",response_model=PlateResponse)
async def detect(file: UploadFile = File(...)):

    path = f"data/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    plate = detect_plate(path)

    text = extract_text(plate)

    save_history(file.filename, text)

    return PlateResponse(plate_number=text)