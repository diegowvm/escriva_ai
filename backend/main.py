from fastapi import FastAPI, UploadFile
import shutil

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Escriva AI rodando"}

@app.post("/upload-image")
async def upload_image(file: UploadFile):
    with open(f"uploads/{file.filename}", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"message": "Imagem recebida"}

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile):
    with open(f"pdfs/{file.filename}", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"message": "PDF recebido"}
