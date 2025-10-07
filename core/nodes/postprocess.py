from __future__ import annotations
from core.state import GraphState

def postprocess(state: GraphState) -> GraphState:
    action = state.next_action
    if state.kb_answer and not any(m.role=="assistant" for m in state.messages):
        state.append_assistant(state.kb_answer)
    if action == "fetch" and state.records:
        state.append_assistant(f"Fetched {len(state.records)} records.")
    if action == "push" and state.push_result:
        state.append_assistant(f"Code push: {state.push_result['status']} (branch: {state.push_result['branch']}).")
    if action == "end":
        state.done = True
        return state
    state.retry_count += 1
    return state
