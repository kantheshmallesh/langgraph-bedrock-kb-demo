from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional

class Message(BaseModel):
    role: str
    content: str

class GraphState(BaseModel):
    tenant_id: str
    user_id: str
    session_id: str

    messages: List[Message] = Field(default_factory=list)

    # Working memory / outputs
    kb_answer: Optional[str] = None
    kb_refs: List[Dict[str, Any]] = Field(default_factory=list)
    records: List[Dict[str, Any]] = Field(default_factory=list)
    push_result: Optional[Dict[str, Any]] = None

    # Control
    next_action: Optional[str] = None
    done: bool = False
    retry_count: int = 0
    max_retries: int = 2

    # scratch pad
    shared: Dict[str, Any] = Field(default_factory=dict)

    def append_user(self, text: str) -> None:
        self.messages.append(Message(role="user", content=text))

    def append_assistant(self, text: str) -> None:
        self.messages.append(Message(role="assistant", content=text))
