from fastapi import APIRouter, UploadFile
from app.utils.file_utils import extract_text

router = APIRouter()

@router.post("/upload")
async def upload(file: UploadFile):
    text = extract_text(file)
    return {"status": "success", "length": len(text)}
