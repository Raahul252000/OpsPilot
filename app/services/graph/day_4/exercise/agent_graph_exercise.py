from langgraph.graph import StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import HumanMessage
from app.services.graph.day_4.exercise.state import AgentState
from app.services.graph.day_4.exercise.nodes import call_model
from app.services.graph import tools

builder = StateGraph(AgentState)

# Register nodes
builder.add_node("llm", call_model)
builder.add_node("tools", ToolNode(tools))

# Define workflow
builder.add_edge(START, "llm")

# Decide whether to execute tools or finish
builder.add_conditional_edges(
    "llm",
    tools_condition
)

# Return tool results to the LLM
builder.add_edge("tools", "llm")

agent_graph = builder.compile()


if __name__ == '__main__':
    result = agent_graph.invoke({
        "messages": [
            HumanMessage(
                content="""
                Investigate the HTTP 500 errors occurring in the user-api service.

                1. Search application logs for related errors.
                2. Fetch service metrics, especially database connection pool utilization and API latency.
                3. Analyze the findings and identify the likely root cause.
                4. If additional information is required, use the available tools.

                Provide a final investigation report with:
                - Findings from logs
                - Service metrics
                - Root cause
                - Recommended solutions
                """
            )
        ]
    })

    for message in result["messages"]:
        message.pretty_print()