from __future__ import annotations
from langgraph.graph import StateGraph, END
from core.state import GraphState
from core.nodes.router import router
from core.nodes.kb_search import kb_search
from core.nodes.system_fetch import system_fetch
from core.nodes.code_push import code_push
from core.nodes.postprocess import postprocess
from core.nodes.finalize import finalize

def build_graph():
    g = StateGraph(GraphState)
    g.add_node("router", router)
    g.add_node("kb_search", kb_search)
    g.add_node("system_fetch", system_fetch)
    g.add_node("code_push", code_push)
    g.add_node("postprocess", postprocess)
    g.add_node("finalize", finalize)
    g.set_entry_point("router")

    def route_selector(state: GraphState) -> str:
        if state.done or state.retry_count >= state.max_retries:
            return "finalize"
        action = state.next_action or "kb"
        return {
            "kb": "kb_search",
            "fetch": "system_fetch",
            "push": "code_push",
            "end": "finalize",
        }.get(action, "kb_search")

    g.add_conditional_edges("router", route_selector, {
        "kb_search": "kb_search",
        "system_fetch": "system_fetch",
        "code_push": "code_push",
        "finalize": "finalize",
    })

    g.add_edge("kb_search", "postprocess")
    g.add_edge("system_fetch", "postprocess")
    g.add_edge("code_push", "postprocess")

    def postprocess_selector(state: GraphState) -> str:
        if state.done or state.retry_count >= state.max_retries:
            return "finalize"
        return "router"

    g.add_conditional_edges("postprocess", postprocess_selector, {
        "router": "router",
        "finalize": "finalize",
    })

    g.add_edge("finalize", END)
    return g.compile()
