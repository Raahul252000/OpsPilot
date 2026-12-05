from app.services.graph.hybrid_graph.state import HybridOpsPilotState
from app.tools.get_service_metrics import get_service_metrics
from app.tools.search_application_logs import search_application_logs
from app.tools.search_knowledge_base import search_knowledge_base
from app.services.llm import ollama_llm
from app.services.graph.hybrid_graph.schemas import InvestigationPlan
from app.services.graph.hybrid_graph.prompts import planner_prompt
from langchain_core.messages import SystemMessage, HumanMessage
from app.services.graph.hybrid_graph.prompts import HYBRID_SYSTEM_PROMPT

rag_tools = [search_knowledge_base]

llm_with_rag = ollama_llm.bind_tools(rag_tools)


def prepare_investigation_node(state: HybridOpsPilotState):
    print("[Node: prepare_investigation_node] Preparing investigation...")

    title = state["title"]
    description = state["description"]
    service = state["service"]

    ollama_llm_struct = ollama_llm.with_structured_output(InvestigationPlan)

    planner_chain = planner_prompt | ollama_llm_struct


    plan = planner_chain.invoke({
        "title": title,
        "description": description,
        "service": service
    })

    print("[Node: prepare_investigation_node] Generated log keywords:", plan.log_keywords)

    return {
        "log_keywords": plan.log_keywords
    }


def search_logs_node(state: HybridOpsPilotState):
    print("[Node: search_logs_node] Searching application logs...")

    result = search_application_logs.invoke({
        "service": state["service"],
        "keywords": state["log_keywords"]
    })

    print("[Node: search_logs_node] Logs retrieved:", result)

    return {
        "logs_result": result
    }


def fetch_metrics_node(state: HybridOpsPilotState):
    print("[Node: fetch_metrics_node] Fetching service metrics...")

    result = get_service_metrics.invoke({
        "service": state["service"]
    })

    print("[Node: fetch_metrics_node] Metrics retrieved:", result)

    return {
        "metrics_result": result
    }


def call_model_node(state: HybridOpsPilotState):
    print("[Node: call_model] Analyzing investigation evidence...")

    messages = [
        SystemMessage(content=HYBRID_SYSTEM_PROMPT),
        HumanMessage(
            content=f"""
            Incident Details:

            Title: {state['title']}
            Description: {state['description']}
            Service: {state['service']}

            Application Logs:
            {state['logs_result']}

            Service Metrics:
            {state['metrics_result']}

            Analyze the evidence and decide whether additional
            historical knowledge is required.
            """
        )
    ]

    response = llm_with_rag.invoke(messages)

    print("[Node: call_model] LLM response:", response)

    return {
        "messages": [response]
    }