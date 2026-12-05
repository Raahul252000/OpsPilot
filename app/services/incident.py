import time
import asyncio
from fastapi.exceptions import HTTPException
from langchain_core.messages import HumanMessage

from app.schemas.incidents import Incidents
from app.services.incident_classifier import classifier_chain
from app.services.incident_investigator import manual_investigator_agent, build_retrieval_query
from app.services.agent.incident_investigator_agent import investigate_with_real_agent
from app.services.graph.incident_graph import incident_graph
from app.services.graph.hybrid_graph.hybrid_graph import hybrid_graph

async def create_new_incident(incident: Incidents):

    print("[A] Starting incident classification...")
    start = time.perf_counter()

    # Step 1: Classify the incident
    classification = classifier_chain.invoke({
        "title": incident.title,
        "description": incident.description,
        "service": incident.service,
    })

    print(f"[A] Incident Classification completed in {time.perf_counter() - start:.1f}s")

    classification_data = classification.model_dump()

    # Step 2: Build a query for knowledge retrieval
    retrieval_query = build_retrieval_query(title=incident.title,
                          description=incident.description,
                          service=incident.service,
                          classification=classification_data)

    print("[B] Starting tool-based investigation")

    # # Calling our manually created agent
    # investigation_result = manual_investigator_agent(
    #     incident_question=retrieval_query
    # )

    # Calling agent created with langchain
    investigation_result = investigate_with_real_agent(incident_question=retrieval_query)
    print("[B] Tool-based investigation completed")
    print(f"Investigation result: {investigation_result}")
    return {
        "title": incident.title,
        "description": incident.description,
        "service": incident.service,
        "status": "open",
        "classification": classification_data,
        "investigation_result": investigation_result,
    }



async def create_new_incident_with_langgraph(incident: Incidents):
    result = await asyncio.to_thread(
        incident_graph.invoke,
        {
            "title": incident.title,
            "description": incident.description,
            "service": incident.service,
        }
    )

    return {
        "title": incident.title,
        "description": incident.description,
        "service": incident.service,
        "status": "open",
        "classification": result["classification"],
        "investigation_result": result["investigation_result"],
    }



from app.services.graph.day_4.agent_graph_with_tools_node import graph_with_tools_node
async def investigate_with_new_tools_node(incident: Incidents):
    initial_state = {
        "messages": [
            HumanMessage(
                content=f"""
                Investigate the following incident.

                Title: {incident.title}
                Description: {incident.description}
                Service: {incident.service}

                Identify the root cause and recommend corrective actions.
                """
            )
        ]
    }
    graph_with_tools_node.invoke(initial_state)



async def Investigate_issue_with_hybrid_agent(incident: Incidents):
    try:
        result = await asyncio.to_thread(
            hybrid_graph.invoke,
            {
                "title": incident.title,
                "description": incident.description,
                "service": incident.service,
            }
        )

        return {
            "status": "success",
            "investigation_result": result.get("messages", [])
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Hybrid investigation failed: {str(exc)}"
        )