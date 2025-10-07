from __future__ import annotations
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from typing import Optional
from dotenv import load_dotenv
from core.graph import build_graph
from core.state import GraphState, Message

load_dotenv()
app = FastAPI(title="LangGraph x Bedrock KB Demo")
graph = build_graph()

class ChatInput(BaseModel):
    tenant_id: str
    user_id: str
    message: str

@app.post("/chat")
async def chat(payload: ChatInput, x_session_id: Optional[str] = Header(default=None, convert_underscores=False)):
    if not x_session_id:
        raise HTTPException(status_code=400, detail="X-Session-Id header is required")
    state = GraphState(
        tenant_id=payload.tenant_id,
        user_id=payload.user_id,
        session_id=x_session_id,
        messages=[Message(role="user", content=payload.message)]
    )
    final_state = graph.invoke(state)
    return {
        "session_id": x_session_id,
        "answer": [m.content for m in final_state.messages if m.role=="assistant"][-1],
        "kb_refs": final_state.kb_refs,
        "records": final_state.records,
        "push_result": final_state.push_result,
        "retry_count": final_state.retry_count,
        "done": final_state.done,
    }
