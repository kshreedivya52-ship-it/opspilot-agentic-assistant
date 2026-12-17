
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from langchain_core.messages import AIMessageChunk
from langgraph.types import Command
from app.agent import agent, pool


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    pool.close()


app = FastAPI(lifespan=lifespan)


class ChatRequest(BaseModel):
    message: str
    thread_id: str


class ApprovalRequest(BaseModel):
    thread_id: str
    decision: str


@app.post('/chat')
def chat(req: ChatRequest):
    config = {'configurable': {'thread_id': req.thread_id}}
    result = agent.invoke({'messages': [{'role': 'user', 'content': req.message}]}, config=config)
    return {'reply': result['messages'][-1].content}

@app.post("/approve")
def approve(req: ApprovalRequest):

    if req.decision not in ["approve", "reject"]:
        raise HTTPException(
            status_code=400,
            detail="Decision must be approve or reject"
        )

    config = {
        "configurable": {
            "thread_id": req.thread_id
        }
    }

    result = agent.invoke(
        Command(
            resume={
                "decisions": [
                    {
                        "type": req.decision
                    }
                ]
            }
        ),
        config=config
    )

    return {
        "status": "completed",
        "messages": [
            message.content
            for message in result.get("messages", [])
            if hasattr(message, "content")
        ]
    }


