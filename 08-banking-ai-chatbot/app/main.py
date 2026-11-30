
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
import json
from contextlib import asynccontextmanager

from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(title="Banking Chatbot Application")


class ChatRequest(BaseModel):
    message: str
    user_context: dict

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # or ["*"] for all origins
    allow_credentials=True,
    allow_methods=["*"],            # or ["GET", "POST", ...]
    allow_headers=["*"],            # or specific headers
)

@app.post("/chatbot")
async def chatbot(request: ChatRequest):

    print(f'/chatbot called - request: {request}')

    return {"response": "Thanks for contacting banking chatbot"}
    

# py -m uvicorn app.main:app --reload --port 9000
