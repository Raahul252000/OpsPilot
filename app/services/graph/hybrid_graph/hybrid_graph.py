from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from app.services.graph.hybrid_graph.state import HybridOpsPilotState

from app.services.graph.hybrid_graph.nodes import (
    prepare_investigation_node,
    search_logs_node,
    fetch_metrics_node,
    call_model_node,
    rag_tools
)




builder = StateGraph(HybridOpsPilotState)

# Register nodes
builder.add_node("prepare_investigation", prepare_investigation_node)
builder.add_node("search_logs", search_logs_node)
builder.add_node("fetch_metrics", fetch_metrics_node)
builder.add_node("llm", call_model_node)
builder.add_node("tools", ToolNode(rag_tools))

# Start
builder.add_edge(START, "prepare_investigation")

# Parallel execution
builder.add_edge("prepare_investigation", "search_logs")
builder.add_edge("prepare_investigation", "fetch_metrics")

# Synchronization: wait for both branches
builder.add_edge("search_logs", "llm")
builder.add_edge("fetch_metrics", "llm")

# LLM decides whether to call RAG
builder.add_conditional_edges(  
    "llm",
    tools_condition,
    {
        "tools": "tools",
        END: END,
    }
)

# Return tool results to LLM
builder.add_edge("tools", "llm")

hybrid_graph = builder.compile()