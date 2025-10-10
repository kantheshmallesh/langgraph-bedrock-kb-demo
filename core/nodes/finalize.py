from core.state import GraphState
def finalize(state: GraphState) -> GraphState:
    state.done = True
    return state
