from typing import Any
from typing_extensions import TypedDict, NotRequired

class IncidentState(TypedDict):
    # Initial incident information
    title: str
    description: str
    service: str

    # Generated during graph execution
    classification: NotRequired[dict[str, Any]]
    investigation_strategy: NotRequired[str]
    retrieval_query: NotRequired[str]
    investigation_result: NotRequired[str]