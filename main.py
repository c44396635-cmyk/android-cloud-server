
from fastapi import FastAPI

app = FastAPI(
    title="Android Cloud Server",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "status": "online",
        "server": "Android Cloud Server",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
