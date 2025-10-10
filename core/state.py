from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class Message(BaseModel):
    role: str
    content: str

class GraphState(BaseModel):
    tenant_id: str
    user_id: str
    session_id: str
    messages: List[Message] = Field(default_factory=list)
    kb_answer: Optional[str] = None
    kb_refs: List[Dict[str, Any]] = Field(default_factory=list)
    next_action: Optional[str] = None
    done: bool = False
    def append_user(self, text: str) -> None:
        self.messages.append(Message(role="user", content=text))
    def append_assistant(self, text: str) -> None:
        self.messages.append(Message(role="assistant", content=text))
