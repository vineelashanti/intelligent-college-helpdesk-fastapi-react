
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.chatbot import CollegeHelpdeskChatbot


app = FastAPI(
    title="Intelligent College Helpdesk Assistant",
    description="Backend API for answering college-related questions",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

chatbot = CollegeHelpdeskChatbot(threshold=0.30)

class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Welcome to Intelligent College Helpdesk Assistant"
    }


@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "FastAPI backend is running"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    user_question = request.question.strip()

    # Check whether the question is empty
    if not user_question:
        raise HTTPException(
            status_code=400,
            detail="Please enter a valid question."
        )

    try:
        
        response = chatbot.get_response(user_question)

        return response

    except Exception:
        # Avoid exposing internal server details
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing your question."
        )

