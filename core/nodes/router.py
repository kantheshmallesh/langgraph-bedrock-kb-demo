from core.state import GraphState
def router(state: GraphState) -> GraphState:
    q = state.messages[-1].content.lower() if state.messages else ""
    state.next_action = "rag"
    return state
