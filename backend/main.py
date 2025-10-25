from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import Optional
from lessons import LESSONS
from problems import PROBLEMS
from study_tips import STUDY_TIPS
from chatbot import math_tutor

app = FastAPI(title="Math Lessons API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SignUpRequest(BaseModel):
    name: str
    email: EmailStr


class ValidateRequest(BaseModel):
    problem_id: str
    selected_answer: int


class ChatRequest(BaseModel):
    question: str
    subject: str
    unit_id: Optional[str] = None


@app.get("/")
def read_root():
    return {"message": "Math Lessons API is running"}


@app.get("/api/lessons/{subject}")
def get_lessons(subject: str):
    """Get lesson content for a subject"""
    subject_lower = subject.lower()
    if subject_lower not in LESSONS:
        raise HTTPException(status_code=404, detail="Subject not found")
    return LESSONS[subject_lower]


@app.get("/api/problems/{subject}")
def get_problems(subject: str):
    """Get practice problems for a subject"""
    subject_lower = subject.lower()
    if subject_lower not in PROBLEMS:
        raise HTTPException(status_code=404, detail="Subject not found")
    
    # Return problems without correct answers
    problems_response = {}
    for unit_id, problems in PROBLEMS[subject_lower].items():
        problems_response[unit_id] = [
            {
                "id": p["id"],
                "question": p["question"],
                "choices": p["choices"]
            }
            for p in problems
        ]
    return problems_response


@app.post("/api/validate")
def validate_answer(request: ValidateRequest):
    """Validate a user's answer to a problem"""
    # Find the problem by ID across all subjects
    for subject, units in PROBLEMS.items():
        for unit_id, problems in units.items():
            for problem in problems:
                if problem["id"] == request.problem_id:
                    is_correct = problem["correct_answer"] == request.selected_answer
                    return {
                        "correct": is_correct,
                        "correct_answer": problem["correct_answer"],
                        "explanation": problem["explanation"]
                    }
    
    raise HTTPException(status_code=404, detail="Problem not found")


@app.post("/api/signup")
def signup(request: SignUpRequest):
    """Mock signup validation"""
    # Simple validation - in a real app, this would check database, etc.
    if len(request.name) < 2:
        raise HTTPException(status_code=400, detail="Name must be at least 2 characters")
    
    # Mock successful signup
    return {
        "success": True,
        "message": "Sign up successful",
        "user": {
            "name": request.name,
            "email": request.email
        }
    }


@app.get("/api/study-tips/{subject}")
def get_study_tips(subject: str):
    """Get AI-generated study tips for a subject"""
    subject_lower = subject.lower()
    if subject_lower not in STUDY_TIPS:
        raise HTTPException(status_code=404, detail="Subject not found")
    return STUDY_TIPS[subject_lower]


@app.post("/api/chat")
def chat_with_tutor(request: ChatRequest):
    """AI chatbot tutor endpoint - provides intelligent math help"""
    try:
        response = math_tutor.get_response(
            question=request.question,
            subject=request.subject,
            unit_id=request.unit_id
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

