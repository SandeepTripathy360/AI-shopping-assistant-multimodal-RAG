from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import UploadFile, File, Form
import shutil
import os
from backend.config import *
from backend.services.rag import ShoppingRAG

app = FastAPI(
    title="AI Shopping Assistant"
)

rag = ShoppingRAG(
    GOOGLE_API_KEY,
    VECTOR_DB_PATH,
    COLLECTION_NAME
)

class QueryRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "AI Shopping Assistant API is running."
    }


@app.post("/chat")
def chat(request: QueryRequest):
    answer = rag.ask(request.question)
    return {
        "answer": answer
    }


@app.post("/chat-with-image")
def chat_with_image(
    image: UploadFile = File(...),
    question: str = Form("")
):

    os.makedirs("uploads", exist_ok=True)

    image_path = os.path.join(
        "uploads",
        image.filename
    )

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(
            image.file,
            buffer
        )

    answer = rag.ask_with_image(
        image_path,
        question
    )
    return {
        "answer": answer
    }


@app.post("/clear-chat")
def clear_chat():
    rag.memory.clear()
    rag.last_filters = None
    return {"message": "Chat cleared"}