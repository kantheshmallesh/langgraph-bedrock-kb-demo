from langgraph.graph import StateGraph, END
from core.state import GraphState
from core.nodes.router import router
from core.nodes.rag import rag
from core.nodes.finalize import finalize

def build_graph():
    g = StateGraph(GraphState)
    g.add_node("router", router)
    g.add_node("rag", rag)
    g.add_node("finalize", finalize)
    g.set_entry_point("router")
    def route_selector(state: GraphState) -> str:
        if state.next_action == "rag":
            return "rag"
        return "finalize"
    g.add_conditional_edges("router", route_selector, {"rag": "rag", "finalize": "finalize"})
    g.add_edge("rag", "finalize")
    g.add_edge("finalize", END)
    return g.compile()
