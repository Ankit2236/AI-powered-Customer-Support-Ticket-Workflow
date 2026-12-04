
from src.classifier import classify_ticket
from src.retriever import retrieve_knowledge
from src.response_generator import generate_response
# from src.approval import request_approval
from langgraph.types import interrupt


# Node 1: Classify customer ticket
def classify_node(state):

    print("\n--- CLASSIFYING TICKET ---")

    result = classify_ticket(state["message"])

    print("Category:", result["category"])
    print("Priority:", result["priority"])
    print("Intent:", result["intent"])

    return {
        "category": result["category"],
        "priority": result["priority"],
        "intent": result["intent"]
    }


# Node 2: Retrieve relevant knowledge
def retrieve_node(state):

    print("\n--- RETRIEVING KNOWLEDGE ---")

    knowledge = retrieve_knowledge(state["message"])

    print("Knowledge retrieved:", len(knowledge), "results")

    return {
        "retrieved_knowledge": knowledge
    }


# Node 3: Generate customer response
def generate_response_node(state):

    print("\n--- GENERATING RESPONSE ---")

    response = generate_response(
        state["message"],
        state["retrieved_knowledge"]
    )

    print("Draft response generated.")

    return {
        "draft_response": response
    }


# Node 4: Human approval

# Node 4: Human approval using LangGraph interrupt
def human_approval_node(state):

    print("\n--- WAITING FOR HUMAN APPROVAL ---")

    decision = interrupt({
        "message": "Please review the generated response.",
        "draft_response": state["draft_response"]
    })

    if decision.get("approved"):

        return {
            "approval_decision": "approved",
            "reviewer_feedback": ""
        }

    return {
        "approval_decision": "rejected",
        "reviewer_feedback": decision.get(
            "feedback",
            "Response rejected by reviewer."
        )
    }



# Node 5: Send approved response (simulation)
def send_response_node(state):

    print("\n--- SENDING RESPONSE ---")

    final_response = state["draft_response"]

    print("Approved response:")
    print(final_response)

    print("Response sent successfully (simulation).")

    return {
        "final_response": final_response,
        "status": "sent"
    }


# Node 6: Escalate rejected ticket
def escalate_ticket_node(state):

    print("\n--- ESCALATING TICKET ---")

    reason = state.get("reviewer_feedback", "")

    print("Ticket escalated.")
    print("Reason:", reason)

    return {
        "escalation_reason": reason,
        "status": "escalated"
    }
