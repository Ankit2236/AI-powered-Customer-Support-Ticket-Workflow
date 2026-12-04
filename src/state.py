
from typing import TypedDict


class SupportState(TypedDict, total=False):

    # Customer ticket details
    ticket_id: str
    customer_name: str
    customer_email: str
    message: str

    # Classification details
    category: str
    priority: str
    intent: str

    # Knowledge retrieval
    retrieved_knowledge: list[str]

    # Generated response
    draft_response: str

    # Human approval
    approval_decision: str
    reviewer_feedback: str

    # Final actions
    final_response: str
    escalation_reason: str
    status: str
