
from langgraph.types import Command
from src.graph import graph


initial_state = {
    "ticket_id": "TICKET-001",
    "customer_name": "Rahul",
    "customer_email": "rahul@example.com",
    "message": "My payment was deducted but my order is still pending.",
    "status": "new"
}

config = {
    "configurable": {
        "thread_id": "ticket-001"
    }
}


if __name__ == "__main__":

    print("\n========== SUPPORT WORKFLOW ==========\n")

    # Start workflow
    result = graph.invoke(initial_state, config=config)

    # Check whether workflow is paused
    if "__interrupt__" in result:

        print("\n========== HUMAN REVIEW ==========\n")

        for interrupt_info in result["__interrupt__"]:
            print("Draft Response:")
            print(interrupt_info.value["draft_response"])

        decision = input(
            "\nApprove response? (yes/no): "
        ).strip().lower()

        if decision == "yes":
            human_decision = {
                "approved": True
            }
        else:
            feedback = input("Enter rejection reason: ")

            human_decision = {
                "approved": False,
                "feedback": feedback
            }

        # Resume workflow
        result = graph.invoke(
            Command(resume=human_decision),
            config=config
        )

    print("\n========== FINAL RESULT ==========\n")

    print("Category:", result.get("category"))
    print("Priority:", result.get("priority"))
    print("Approval:", result.get("approval_decision"))
    print("Final Status:", result.get("status"))

    if result.get("final_response"):
        print("\nFinal Response:")
        print(result["final_response"])

    if result.get("escalation_reason"):
        print("\nEscalation Reason:")
        print(result["escalation_reason"])
