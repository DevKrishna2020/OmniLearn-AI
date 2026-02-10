import os
from pydantic import BaseModel

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil

from graph import study_graph
from progress import save_attempt, get_analytics
from auto_grading_logic import auto_grade
from pdf_utils import process_pdf

app = FastAPI(title="OmniLearn AI",
    description="AI-powered study agent for PDF-based personalized learning",
    version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global PDF vector store (hackathon-safe)
VECTORSTORE = None


# ---------- Request Models ----------
class StudyRequest(BaseModel):
    mode: str                 # ask | mcq | questionnaire
    question: str = ""
    difficulty: str | None = None
    student_id: str | None = None


class QuizSubmission(BaseModel):
    student_id: str
    difficulty: str
    correct_answers: list[str]
    student_answers: list[str]


# ---------- Routes ----------
@app.get("/")
def health():
    return {"status": "AI Study Assistant running"}


@app.post("/upload-pdf")
def upload_pdf(file: UploadFile = File(...)):
    global VECTORSTORE

    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    VECTORSTORE = process_pdf(file_path)
    return {"message": "PDF uploaded and processed successfully"}


@app.post("/study")
def study(request: StudyRequest):
    if VECTORSTORE is None:
        raise HTTPException(status_code=400, detail="Upload a PDF first")

    result = study_graph({
        "vectorstore": VECTORSTORE,   # ✅ THIS WAS MISSING
        "difficulty": request.difficulty,
        "mode": request.mode
    })

    return result


@app.post("/grade")
def grade_quiz(data: QuizSubmission):
    result = auto_grade(
        data.correct_answers,
        data.student_answers
    )

    save_attempt(
        data.student_id,
        data.difficulty,
        result["score"],
        result["total"]
    )

    return result


@app.get("/analytics/{student_id}")
def analytics(student_id: str):
    return get_analytics(student_id)

CURRENT_API_KEY = None

class APIKeyRequest(BaseModel):
    api_key: str

@app.post("/set-api-key")
def set_api_key(req: APIKeyRequest):
    global CURRENT_API_KEY
    CURRENT_API_KEY = req.api_key
    os.environ["OPENAI_API_KEY"] = req.api_key
    return {"status": "API key set successfully"}