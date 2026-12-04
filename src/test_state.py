
from src.state import SupportState

ticket: SupportState = {
    "ticket_id": "TICKET-001",
    "customer_name": "Ankit",
    "customer_email": "ankit@example.com",
    "message": "My payment was deducted but my order is pending.",
    "category": "",
    "priority": "",
    "intent": "",
    "retrieved_knowledge": [],
    "draft_response": "",
    "approval_decision": "",
    "reviewer_feedback": "",
    "final_response": "",
    "escalation_reason": "",
    "status": "new"
}

print("Ticket State Created Successfully!")
print(ticket)
