from __future__ import annotations
from core.state import GraphState

def router(state: GraphState) -> GraphState:
    if not state.messages or state.messages[-1].role != "user":
        state.next_action = "end"
        return state

    q = state.messages[-1].content.lower()
    if "push" in q or "github" in q:
        state.next_action = "push"
    elif "fetch" in q or "records" in q:
        state.next_action = "fetch"
    else:
        state.next_action = "kb"
    return state
