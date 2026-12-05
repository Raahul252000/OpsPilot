from typing_extensions import TypedDict
from langgraph.graph import START, END, StateGraph

class InvestigationState(TypedDict):
    incident: str
    attempts: int
    findings: str
    investigation_complete: bool

def investigate(state: InvestigationState):
    attempts = state["attempts"] + 1

    print(f"Investigation attempt: {attempts}")

    if attempts == 1:
        findings = "Insufficient evidence found"
    else:
        findings = "Root cause identified: Database connection pool exhaustion"

    print(findings)

    return {
        "attempts": attempts,
        "findings": findings
    }


def evaluate_findings(state: InvestigationState):
    print("Evaluating investigation findings...")

    if "Root cause identified" in state["findings"]:
        return {"investigation_complete": True}

    return {"investigation_complete": False}


def route_investigation(state: InvestigationState):
    if state["investigation_complete"]:
        return "end"

    return "investigate"



# Build Graph
builder = StateGraph(InvestigationState)

builder.add_node("investigate", investigate)
builder.add_node("evaluate_findings", evaluate_findings)

builder.add_edge(START, "investigate")
builder.add_edge("investigate", "evaluate_findings")


builder.add_conditional_edges(
    "evaluate_findings",
    route_investigation,
    {
        "investigate": "investigate",
        "end": END
    }
)

loop_graph = builder.compile()


if __name__ == "__main__":
    result = loop_graph.invoke({
        "incident": "User API database connection issues",
        "attempts": 0,
        "findings": "",
        "investigation_complete": False
    })

    print("\nFinal Result:")
    print(result)

