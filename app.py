from fastapi import FastAPI, UploadFile, File
import whisper

app = FastAPI()

model = whisper.load_model("base")

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):

    with open(file.filename, "wb") as f:
        f.write(await file.read())

    result = model.transcribe(file.filename)

    return {
        "transcript": result["text"]
    }