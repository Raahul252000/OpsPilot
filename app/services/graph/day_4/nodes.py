from app.tools.get_service_metrics import get_service_metrics
from app.tools.search_knowledge_base import search_knowledge_base
from app.tools.search_application_logs import search_application_logs
from app.services.llm import ollama_llm
from app.services.graph.day_4.state import OpsPilotState
from langchain_core.messages import SystemMessage
from app.services.agent.incident_investigator_agent import SYSTEM_PROMPT

tools = [search_application_logs, get_service_metrics, search_knowledge_base]
llm_with_tools = ollama_llm.bind_tools(tools)


def call_model(state: OpsPilotState):
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"]
    ]

    print("[Node]: Calling LLM...")
    response = llm_with_tools.invoke(messages)

    print("LLM Response:", response)

    return {
        "messages": [response]
    }

