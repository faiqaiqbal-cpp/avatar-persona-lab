from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from avatar_engine import AvatarEngine


app = FastAPI(
    title="Avatar Persona Lab API",
    description="A small AI avatar backend that returns replies with emotion, expression, gesture, and tone cues.",
    version="1.0.0",
)

engine = AvatarEngine()


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str
    emotion: str
    expression: str
    gesture: str
    tone: str


@app.get("/")
def home():
    return {
        "message": "Avatar Persona Lab API is running.",
        "docs": "Open /docs to test the API.",
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        response = engine.chat(request.message)

        return ChatResponse(
            reply=response.reply,
            emotion=response.emotion,
            expression=response.expression,
            gesture=response.gesture,
            tone=response.tone,
        )

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.post("/reset")
def reset_chat():
    engine.reset_history()
    return {"message": "Conversation memory cleared."}