from app.services.llm import ollama_llm
from app.services.graph import tools
from app.services.graph.day_4.exercise.state import AgentState


# Bind available tools to the LLM
llm_with_tools = ollama_llm.bind_tools(tools)


def call_model(state: AgentState):

    print("[Node]: Calling LLM...")

    response = llm_with_tools.invoke(
        state["messages"]
    )

    print("LLM Response:", response)

    return {
        "messages": [response]
    }