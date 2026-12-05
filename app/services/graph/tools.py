from langchain_core.tools import tool


@tool
def search_application_logs(service: str, query: str) -> str:
    """Search application logs for errors related to a service."""

    print(f"Searching logs for {service}...")

    return (
        "Found multiple HTTP 500 errors. "
        "Logs indicate database connection timeout."
    )


@tool
def get_service_metrics(service: str) -> str:
    """Fetch CPU, memory, latency and database connection metrics."""

    print(f"Fetching metrics for {service}...")

    return (
        "Database connection pool utilization: 98%. "
        "Average API latency: 4.5 seconds."
    )


tools = [
    search_application_logs,
    get_service_metrics
]