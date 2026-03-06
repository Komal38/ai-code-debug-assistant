from fastapi import FastAPI
from pydantic import BaseModel
from ai_engine import analyze_code
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class CodeInput(BaseModel):
    code: str

@app.post("/analyze")
def analyze(data: CodeInput):
    result = analyze_code(data.code)
    return {"result": result}