from langchain_core.messages import HumanMessage

from app.services.graph.day_4 import agent_graph

if __name__ == '__main__':

    result = agent_graph.invoke({
        "messages": [
            HumanMessage(
                content=(
                    "Investigate HTTP 500 errors in user-api. "
                    "Check application logs and service metrics. "
                    "Identify the likely root cause."
                )
            )
        ]
    })

    for message in result["messages"]:
        message.pretty_print()