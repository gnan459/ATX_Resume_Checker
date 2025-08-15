from fastapi import FastAPI, UploadFile, File
from parser import extract_text
from lang_extract import extract_entities
from matcher import match_entities
import json




app = FastAPI()

@app.get("/status")
def get_status():
    return {"status" : "ATX Resume Checker is running"}

@app.post("/upload-resume")
async def upload_resume(file : UploadFile = File(...)):
    contents = await file.read()
    text = extract_text(contents, file.filename)
    entities = extract_entities(text)

    with open("Checklist.json") as f:
        checklist = json.load(f)

    result = match_entities(entities.extractions, checklist)
    return result