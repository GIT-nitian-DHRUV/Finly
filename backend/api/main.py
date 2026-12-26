from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
  title = "Finly API",
  description = "AI_Powered Investor Intelligence Platform",
  version = "1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def rooo():
    return {
        "message": "Finly API is running",
        "status": "Running"
    } 

@app.get("/health")
def health_check():
    return {
        "message": "Finly API is healthy",
        "status": "Healthy",
        "service": "Finly Backend"
    }