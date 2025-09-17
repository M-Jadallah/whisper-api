from fastapi import FastAPI, File, UploadFile
import whisper
import os

app = FastAPI()

# تحميل الموديل (ممكن تغيره: tiny, base, small, medium, large)
model_name = os.getenv("WHISPER_MODEL", "base")
model = whisper.load_model(model_name)

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    audio_path = f"temp_{file.filename}"
    with open(audio_path, "wb") as f:
        f.write(await file.read())

    # تحويل الصوت لنص
    result = model.transcribe(audio_path, language="ar")

    # حذف الملف بعد الاستخدام
    os.remove(audio_path)

    return {"text": result["text"]}
