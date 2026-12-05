from pprint import pprint

from app.services.graph.incident_graph import incident_graph


if __name__ == "__main__":

    result = incident_graph.invoke({
        "title": "Database connection timeout",
        "description": (
            "The user-api service is experiencing "
            "database connection timeouts."
        ),
        "service": "user-api",
    })

    print("\n========== Classification ==========")
    pprint(result["classification"])

    print("\n========== Retrieval Query ==========")
    print(result["retrieval_query"])

    print("\n========== Investigation ==========")
    print(result["investigation_result"])