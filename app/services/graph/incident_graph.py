from langgraph.graph import START, END, StateGraph
from app.services.graph.state import IncidentState
from app.services.graph.nodes import (
    classify_incident_node,
    prepare_investigation_query_node,
    investigate_incident_node,
    deep_investigation_node,
    standard_investigation_node,
    basic_investigation_node,
    route_by_severity
)

# Create graph builder
builder = StateGraph(IncidentState)

# Register Nodes
builder.add_node("classify_incident",classify_incident_node)
builder.add_node("deep_investigation", deep_investigation_node)
builder.add_node("standard_investigation", standard_investigation_node)
builder.add_node("basic_investigation", basic_investigation_node)
builder.add_node("prepare_investigation_query",prepare_investigation_query_node)
builder.add_node("investigate_incident",investigate_incident_node)


# Define Execution flow
builder.add_edge(START, "classify_incident")

# Define conditional Edge
builder.add_conditional_edges(
    "classify_incident",
    route_by_severity
)

# Connect all branches to the common workflow
builder.add_edge("deep_investigation", "prepare_investigation_query")
builder.add_edge("standard_investigation", "prepare_investigation_query")
builder.add_edge("basic_investigation", "prepare_investigation_query")

builder.add_edge("prepare_investigation_query", "investigate_incident")
builder.add_edge("investigate_incident", END)

# Compile graph
incident_graph = builder.compile()

