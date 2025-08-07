
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import spacy
from fastapi.responses import FileResponse

app = FastAPI()

app.mount("/static", StaticFiles(directory="/home/legbedje/Documents/cv-summarizer/static"), name="static")

nlp = spacy.load("en_core_web_sm")

class Cv(BaseModel):
    text: str

@app.post("/summarize")
async def summarize(cv: Cv):
    doc = nlp(cv.text)
    sentences = [sent.text for sent in doc.sents]
    # Simple summarization: return the first 3 sentences
    summary = " ".join(sentences[:3])
    return {"summary": summary}

@app.get("/")
async def read_root():
    return FileResponse('/home/legbedje/Documents/cv-summarizer/static/index.html')
