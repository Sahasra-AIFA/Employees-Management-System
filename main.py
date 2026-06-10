from fastapi import FastAPI

# custom imports
from app_router import api_router

app = FastAPI(
    title="AI Agent API"
)

app.include_router(api_router)


@app.get("/")
def home():
    return {"message": "AI Agent FastAPI running successfully"}