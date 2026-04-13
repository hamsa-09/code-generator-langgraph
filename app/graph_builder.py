from langgraph.graph import StateGraph, START, END
from app.state import CodeState
from app.nodes import generate_pseudo, human_approval, generate_python
from app.router import approval_router


def build_graph():
    builder = StateGraph(CodeState)

    builder.add_node("generate_pseudo", generate_pseudo)
    builder.add_node("human_approval", human_approval)
    builder.add_node("generate_python", generate_python)

    builder.add_edge(START, "generate_pseudo")
    builder.add_edge("generate_pseudo", "human_approval")

    builder.add_conditional_edges(
        "human_approval",
        approval_router,
    )

    builder.add_edge("generate_python", END)

    return builder.compile()
