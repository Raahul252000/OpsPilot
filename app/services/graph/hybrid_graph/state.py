from typing_extensions import TypedDict
from typing import NotRequired, Annotated
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class HybridOpsPilotState(TypedDict):
    # Incident information
    title: str
    description: str
    service: str

    # Investigation preparation
    log_keywords: NotRequired[list[str]]

    # Parallel investigation results
    logs_result: NotRequired[str]
    metrics_result: NotRequired[str]

    # LLM and tool conversation history
    messages: Annotated[list[AnyMessage], add_messages]


