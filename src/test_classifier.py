
from src.classifier import classify_ticket

message = "My payment was deducted but my order is still pending."

result = classify_ticket(message)

print("\nTicket Classification:")
print("Category:", result["category"])
print("Priority:", result["priority"])
print("Intent:", result["intent"])
