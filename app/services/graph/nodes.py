from app.services.incident_classifier import classifier_chain
from app.services.incident_investigator import build_retrieval_query
from app.services.agent.incident_investigator_agent import investigate_with_real_agent
from app.services.graph.state import IncidentState


def classify_incident_node(state: IncidentState):
    print("[Node]: classify_incident_node")
    print("Classifying incident...")

    classification = classifier_chain.invoke({
        "title": state["title"],
        "description": state["description"],
        "service": state["service"]
    })

    return {
        "classification": classification.model_dump()
    }


def prepare_investigation_query_node(state: IncidentState):
    print("[Node]: prepare_investigation_query_node")
    print("Building investigation query...")

    retrieval_query = build_retrieval_query(
        title=state["title"],
        description=state["description"],
        service=state["service"],
        classification=state["classification"]
    )

    strategy_instructions = {
        "deep": (
            "Perform a deep investigation. Correlate logs, metrics, "
            "knowledge-base information, identify root causes, "
            "and provide detailed remediation steps."
        ),
        "standard": (
            "Perform a standard investigation. Examine relevant logs, "
            "metrics, and knowledge-base information. Identify the "
            "likely cause and recommend diagnostic steps."
        ),
        "basic": (
            "Perform a basic investigation. Identify the most relevant "
            "information and provide concise findings and recommendations."
        )
    }

    strategy = state["investigation_strategy"]

    retrieval_query = (
        f"{retrieval_query}\n\n"
        f"Investigation strategy: {strategy}\n"
        f"{strategy_instructions[strategy]}"
    )

    return {
        "retrieval_query": retrieval_query
    }


def investigate_incident_node(state: IncidentState):
    print("[Node]: investigate_incident_node")
    print("Starting incident investigation...")

    investigation_result = investigate_with_real_agent(
        incident_question=state["retrieval_query"]
    )

    return {
        "investigation_result": investigation_result
    }

def route_by_severity(state: IncidentState):
    severity = state["classification"]["severity"].lower()

    if severity == "critical":
        return "deep_investigation"

    elif severity == "high":
        return "standard_investigation"

    else:
        return "basic_investigation"


def deep_investigation_node(state: IncidentState):
    print("[Node]: deep_investigation_node")

    return {
        "investigation_strategy": "deep"
    }


def standard_investigation_node(state: IncidentState):
    print("[Node]: standard_investigation_node")

    return {
        "investigation_strategy": "standard"
    }


def basic_investigation_node(state: IncidentState):
    print("[Node]: basic_investigation_node")

    return {
        "investigation_strategy": "basic"
    }

