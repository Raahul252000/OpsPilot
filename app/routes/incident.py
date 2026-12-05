from fastapi import APIRouter
from app.schemas.incidents import Incidents, IncidentResponse
from app.services.incident import (create_new_incident, create_new_incident_with_langgraph,
                                   investigate_with_new_tools_node, Investigate_issue_with_hybrid_agent)



router = APIRouter(prefix="/incidents")

@router.post("/langchain", response_model=IncidentResponse, tags=["langChain"])
async def create_incidents_langchain(incidents: Incidents):
    res = await create_new_incident(incidents)
    return res



@router.post("/langgraph", response_model=IncidentResponse, tags=["langGraph"])
async def create_incidents_with_langgraph(incidents: Incidents):
    res = await create_new_incident_with_langgraph(incidents)
    return res


@router.post("/langgraph_with_tool_node", tags=["langGraph"])
async def investigate_with_tool_node(incidents: Incidents):
    res = await investigate_with_new_tools_node(incidents)
    return res


@router.post("/investigate_with_hybrid_graph_agent", tags=["langGraph"])
async def investigate_with_tool_node(incidents: Incidents):
    res = await Investigate_issue_with_hybrid_agent(incidents)
    return res