
def request_approval(draft_response: str):

    print("\n========== HUMAN APPROVAL ==========")

    print("\nGenerated Response:\n")
    print(draft_response)

    print("\n====================================")

    decision = input(
        "\nApprove this response? (yes/no): "
    ).strip().lower()

    if decision == "yes":
        return {
            "approval_decision": "approved",
            "reviewer_feedback": ""
        }

    elif decision == "no":
        feedback = input(
            "Enter reason for rejection: "
        )

        return {
            "approval_decision": "rejected",
            "reviewer_feedback": feedback
        }

    else:
        return {
            "approval_decision": "pending",
            "reviewer_feedback": "Invalid approval decision"
        }
