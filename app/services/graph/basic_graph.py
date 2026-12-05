from typing_extensions import TypedDict

# Step 1: Define the State
class IncidentState(TypedDict):
    incident: str
    category: str
    summary: str
    investigation_result: str

# Step 2: Create Nodes

# Node 1:
def classify_incident(state: IncidentState):

    print("Classifying incident...")

    incident = state["incident"]

    if "database" in incident.lower():
        category = "database"
    else:
        category = "unknown"

    return {
        "category": category
    }

# Node 2:
def generate_summray(state: IncidentState):
    category = state["category"]
    print(f"Generating summary from the received Category: {category}...")\

    summary = "Dummy summary for the received category"
    return {
        "summary": summary
    }

# Node 3:
def investigate_incident(state: IncidentState):

    print("Investigating incident...")

    category = state["category"]

    result = f"Investigation started for {category} incident"

    return {
        "investigation_result": result
    }


# Step 3: Build the graph
from langgraph.graph import StateGraph, START, END

# 3.1: Instantiate graph
builder = StateGraph(IncidentState)

# 3.2 Register nodes
builder.add_node("classify", classify_incident)
builder.add_node("summary", generate_summray)
builder.add_node("investigate", investigate_incident)

# 3.3 Connect nodes
builder.add_edge(START, "classify")
builder.add_edge("classify", "summary")
builder.add_edge("summary", "investigate")
builder.add_edge("investigate", END)

# 3.4 Compile
graph = builder.compile()

if __name__ == "__main__":
    # Step 4: Execute the graph

    result = graph.invoke({
        "incident": "Database connection timeout",
        "category": "",
        "investigation_result": ""
    })
    print("================ Result ================ ")
    print(result)