
from langgraph.graph import StateGraph, START, END

from src.state import SupportState
from langgraph.checkpoint.memory import InMemorySaver

from src.nodes import (
    classify_node,
    retrieve_node,
    generate_response_node,
    human_approval_node,
    send_response_node,
    escalate_ticket_node
)


# Routing after human approval
def route_after_approval(state: SupportState):

    if state.get("approval_decision") == "approved":
        return "send"

    return "escalate"


# Create graph
builder = StateGraph(SupportState)


# Add nodes
builder.add_node("classify", classify_node)
builder.add_node("retrieve", retrieve_node)
builder.add_node("generate", generate_response_node)
builder.add_node("approval", human_approval_node)
builder.add_node("send", send_response_node)
builder.add_node("escalate", escalate_ticket_node)


# Define workflow
builder.add_edge(START, "classify")
builder.add_edge("classify", "retrieve")
builder.add_edge("retrieve", "generate")
builder.add_edge("generate", "approval")


# Conditional routing
builder.add_conditional_edges(
    "approval",
    route_after_approval,
    {
        "send": "send",
        "escalate": "escalate"
    }
)


builder.add_edge("send", END)
builder.add_edge("escalate", END)


# Add memory-based checkpointing
checkpointer = InMemorySaver()

# Compile graph with checkpointing
graph = builder.compile(checkpointer=checkpointer)