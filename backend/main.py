from fastapi import FastAPI

from backend.models.chat_models import (
    ChatRequest,
    ChatResponse
)

from backend.services.ollama_service import (
    ask_llm
)

app = FastAPI(
    title="AI Study Mentor API"
)

@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }

@app.post(
    "/chat",
    response_model=ChatResponse
)
def chat_endpoint(
    request: ChatRequest
):

    answer = ask_llm(
        request.question
    )

    return ChatResponse(
        answer=answer
    )