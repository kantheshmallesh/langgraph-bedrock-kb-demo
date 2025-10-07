from __future__ import annotations
from core.state import GraphState

def system_fetch(state: GraphState) -> GraphState:
    state.records = [{"id": f"rec-{i}", "status": "ok" if i%2 else "closed"} for i in range(1,6)]
    if "push" in state.messages[-1].content.lower():
        state.next_action = "push"
    else:
        state.next_action = "end"
    return state
