from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from PIL import Image
import pytesseract
import shutil
import os

app = FastAPI(
    title="Doc Parser API",
    description="API para extrair texto de documentos usando Python e OCR.",
    version="0.2.0"
)


@app.get("/")
def home():
    return {"message": "Doc Parser API funcionando", "status": "ok"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/extract")
async def extract_file(file: UploadFile = File(...)):
    temp_file = f"temp_{file.filename}"

    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        image = Image.open(temp_file)
        text = pytesseract.image_to_string(image)

        return JSONResponse(
            content={
                "filename": file.filename,
                "extracted_text": text
            }
        )

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )

    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)
