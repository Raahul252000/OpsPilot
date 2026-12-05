from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from app.services.graph.day_4.state import OpsPilotState
from app.services.graph.day_4.nodes import call_model, tools


# Build stategraph
builder = StateGraph(OpsPilotState)

# Register nodes
builder.add_node("llm", call_model)
builder.add_node("tools", ToolNode(tools))

# Defile flow

builder.add_edge(START, "llm")
builder.add_conditional_edges(
    "llm",
    tools_condition
)
builder.add_edge("tools", "llm")

graph_with_tools_node = builder.compile()