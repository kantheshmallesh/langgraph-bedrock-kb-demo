from __future__ import annotations
from core.state import GraphState

def finalize(state: GraphState) -> GraphState:
    if not any(m.role=="assistant" for m in state.messages):
        state.append_assistant("Completed.")
    state.done = True
    return state
