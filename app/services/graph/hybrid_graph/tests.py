from app.services.graph.hybrid_graph.nodes import prepare_investigation_node, fetch_metrics_node
from app.services.graph.hybrid_graph.hybrid_graph import hybrid_graph

if __name__ == '__main__':
    # prepare_investigation_node({
    #     "title": "User API returning HTTP 500 errors",
    #     "description": "The user-api service is experiencing intermittent HTTP 500 errors. Logs suggest database connection pool exhaustion, with connection acquisition timeouts and slow database queries. Investigate the likely cause, correlate the application logs with the available runbooks, and recommend diagnostic steps.",
    #     "service": "user-api"
    #     })
    #
    # fetch_metrics_node({
    #     "service": "user-api"
    # })

    hybrid_graph.invoke({
        "title": "User API returning HTTP 500 errors",
        "description": "The user-api service is experiencing intermittent HTTP 500 errors. Logs suggest database connection pool exhaustion, with connection acquisition timeouts and slow database queries. Investigate the likely cause, correlate the application logs with the available runbooks, and recommend diagnostic steps.",
        "service": "user-api"
    })