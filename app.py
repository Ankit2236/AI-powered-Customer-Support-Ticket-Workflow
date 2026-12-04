
import streamlit as st

from langgraph.types import Command
from src.graph import graph


st.set_page_config(
    page_title="Support Ticket Workflow",
    page_icon="🎫",
    layout="centered"
)

st.title("🎫 AI Support Ticket Workflow")
st.write("Classify, retrieve, generate and review customer support responses.")


# Initialize session state
if "workflow_result" not in st.session_state:
    st.session_state.workflow_result = None

if "workflow_config" not in st.session_state:
    st.session_state.workflow_config = None

if "workflow_status" not in st.session_state:
    st.session_state.workflow_status = "idle"


# Ticket submission form
st.subheader("Create Support Ticket")

with st.form("ticket_form"):

    ticket_id = st.text_input("Ticket ID", value="TICKET-001")
    customer_name = st.text_input("Customer Name")
    customer_email = st.text_input("Customer Email")

    message = st.text_area(
        "Customer Message",
        placeholder="Describe the customer's issue..."
    )

    submitted = st.form_submit_button("Process Ticket")

    if submitted:

        if not message.strip():
            st.error("Please enter a customer message.")

        else:
            config = {
                "configurable": {
                    "thread_id": ticket_id
                }
            }

            initial_state = {
                "ticket_id": ticket_id,
                "customer_name": customer_name,
                "customer_email": customer_email,
                "message": message,
                "status": "new"
            }

            with st.spinner("Processing support ticket..."):

                result = graph.invoke(
                    initial_state,
                    config=config
                )

            st.session_state.workflow_result = result
            st.session_state.workflow_config = config
            st.session_state.workflow_status = "pending"


# Human approval section
result = st.session_state.workflow_result

if result:

    if "__interrupt__" in result:

        st.subheader("Human Approval Required")

        draft = result["__interrupt__"][0].value["draft_response"]

        st.text_area(
            "Generated Customer Response",
            value=draft,
            height=250,
            disabled=True
        )

        st.write("Review the generated response before approving.")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Approve Response", type="primary"):

                final_result = graph.invoke(
                    Command(resume={"approved": True}),
                    config=st.session_state.workflow_config
                )

                st.session_state.workflow_result = final_result
                st.session_state.workflow_status = "completed"
                st.rerun()

        with col2:
            if st.button("Reject Response"):

                st.session_state.workflow_status = "rejecting"
                st.rerun()

    elif st.session_state.workflow_status == "rejecting":

        feedback = st.text_area("Rejection Reason")

        if st.button("Submit Rejection"):

            final_result = graph.invoke(
                Command(
                    resume={
                        "approved": False,
                        "feedback": feedback
                    }
                ),
                config=st.session_state.workflow_config
            )

            st.session_state.workflow_result = final_result
            st.session_state.workflow_status = "completed"
            st.rerun()

    else:

        st.subheader("Workflow Result")

        st.write("Category:", result.get("category"))
        st.write("Priority:", result.get("priority"))
        st.write("Intent:", result.get("intent"))
        st.write("Approval:", result.get("approval_decision"))
        st.write("Final Status:", result.get("status"))

        if result.get("final_response"):
            st.success("Response sent successfully (simulation).")
            st.text_area(
                "Final Response",
                value=result["final_response"],
                height=200
            )

        if result.get("escalation_reason"):
            st.warning("Ticket escalated.")
            st.write("Reason:", result["escalation_reason"])


if st.button("Start New Ticket"):
    st.session_state.workflow_result = None
    st.session_state.workflow_config = None
    st.session_state.workflow_status = "idle"
    st.rerun()
