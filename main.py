from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Request(BaseModel):
    text: str

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.post("/analyze")
def analyze(req: Request):

    text = req.text

    return {
        "result": f"""
📄 Was ist das:
Это официальное письмо или сообщение.

📌 Что это значит:
{text}

📍 Что делать:
1. Внимательно прочитать письмо  
2. Проверить сроки  
3. При необходимости ответить  

⚠️ Важно:
Не игнорируй это письмо.
"""
    }