from fastapi import FastAPI

app = FastAPI(
    title="Multimodal Ecommerce RAG",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "message": "Multimodal Ecommerce RAG API is running."
    }