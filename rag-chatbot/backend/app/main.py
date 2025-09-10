from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import health

app = FastAPI(
    title="RAG Chatbot Backend",
    description="Backend API for the Next.js RAG Chatbot.",
    version="0.1.0",
)

# Configure CORS to allow communication from the Next.js frontend
# In a production environment, you would restrict origins to your frontend URL.
origins = [
    "http://localhost",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the API router for the health endpoint
app.include_router(health.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the RAG Chatbot API!"}
