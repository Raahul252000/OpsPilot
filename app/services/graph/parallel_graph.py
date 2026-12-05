import operator
from typing import Annotated
from typing_extensions import TypedDict

class InvestigationState(TypedDict):
    incident: str
    findings: Annotated[list[str], operator.add]


def start_investigation(state: InvestigationState):
    print("[Node]: Starting parallel investigation...")
    return {}


def search_logs(state: InvestigationState):
    print("[Node]: Searching application logs...")

    return {
        "findings": [
            "Database connection timeout found in application logs"
        ]
    }


def fetch_metrics(state: InvestigationState):
    print("[Node]: Fetching service metrics...")

    return {
        "findings": [
            "Database connection pool usage is at 98%"
        ]
    }


def search_knowledge_base(state: InvestigationState):
    print("[Node]: Searching knowledge base...")

    return {
        "findings": [
            "Runbook recommends checking connection pool saturation"
        ]
    }


def summarize_findings(state: InvestigationState):
    print("[Node]: Combining investigation findings...")

    for finding in state["findings"]:
        print("-", finding)

    return {}



from langgraph.graph import START, END, StateGraph

builder = StateGraph(InvestigationState)

# Register nodes
builder.add_node("start_investigation", start_investigation)
builder.add_node("search_logs", search_logs)
builder.add_node("fetch_metrics", fetch_metrics)
builder.add_node("search_knowledge_base", search_knowledge_base)
builder.add_node("summarize_findings", summarize_findings)

# Define graph flow
builder.add_edge(START, "start_investigation")

# Fan-out: one source → multiple branches
builder.add_edge("start_investigation", "search_logs")
builder.add_edge("start_investigation", "fetch_metrics")
builder.add_edge("start_investigation", "search_knowledge_base")

# Fan-in: multiple branches → one downstream node
builder.add_edge("search_logs", "summarize_findings")
builder.add_edge("fetch_metrics", "summarize_findings")
builder.add_edge("search_knowledge_base", "summarize_findings")

builder.add_edge("summarize_findings", END)

# Compile graph
parallel_graph = builder.compile()

if __name__ == "__main__":
    result = parallel_graph.invoke({
        "incident": "User API database connection pool exhaustion",
        "findings": []
    })

    print("\nFinal State:")
    print(result)