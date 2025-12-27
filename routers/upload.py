from fastapi import APIRouter, File, UploadFile, HTTPException
import os
import shutil

router = APIRouter(prefix="/upload", tags=["Upload"])

# Папка для загруженных файлов
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@router.post("/")
async def upload_file(file: UploadFile = File(...)):
    file_location = os.path.join(UPLOAD_FOLDER, file.filename)
    try:
        with open(file_location, "wb") as f:
            shutil.copyfileobj(file.file, f)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving file: {e}")
    
    return {"filename": file.filename, "path": file_location}
