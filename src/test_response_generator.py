from src.retriever import retrieve_knowledge
from src.response_generator import generate_response


if __name__ == "__main__":

    message = "My payment was deducted but my order is still pending."

    print("Retrieving knowledge...")

    knowledge = retrieve_knowledge(message)

    print("Generating response...")

    response = generate_response(message, knowledge)

    print("\nGenerated Customer Response:\n")
    print(response)