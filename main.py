from fastapi import FastAPI, UploadFile, File
from fastapi.responses import PlainTextResponse
from openai import OpenAI

app = FastAPI()
client = OpenAI()  # Automatically reads OPENAI_API_KEY

@app.post("/transcribe", response_class=PlainTextResponse)
async def transcribe(file: UploadFile = File(...)):
    transcript = client.audio.transcriptions.create(
        model="whisper-1",
        file=(file.filename, await file.read(), file.content_type),
        response_format="text"
    )
    return transcript