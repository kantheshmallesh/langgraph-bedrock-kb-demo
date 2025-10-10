from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from typing import Optional
from dotenv import load_dotenv
from core.graph import build_graph
from core.state import GraphState, Message
from memory.ddb import ensure_table, get_messages, put_messages

load_dotenv()
app = FastAPI(title="Agent Core RAG Demo")
graph = build_graph()
ensure_table()

class ChatInput(BaseModel):
    tenant_id: str
    user_id: str
    message: str

@app.post("/chat")
async def chat(payload: ChatInput, x_session_id: Optional[str] = Header(default=None, convert_underscores=False)):
    if not x_session_id:
        raise HTTPException(status_code=400, detail="X-Session-Id header is required")
    history = get_messages(payload.tenant_id, payload.user_id, x_session_id, limit=6)
    msgs = [Message(role=m["role"], content=m["content"]) for m in history]
    msgs.append(Message(role="user", content=payload.message))
    state = GraphState(tenant_id=payload.tenant_id, user_id=payload.user_id, session_id=x_session_id, messages=msgs)
    final_state = graph.invoke(state)
    messages_to_save = [{"role": m.role, "content": m.content} for m in final_state.messages]
    put_messages(payload.tenant_id, payload.user_id, x_session_id, messages_to_save[-12:])
    answer = [m.content for m in final_state.messages if m.role=="assistant"]
    return {"session_id": x_session_id, "answer": (answer[-1] if answer else None), "kb_refs": final_state.kb_refs, "done": final_state.done}
