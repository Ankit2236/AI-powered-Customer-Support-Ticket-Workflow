
from src.approval import request_approval

draft = """
Hello,

Your payment has been deducted, but your order is still pending.

Please wait for up to 30 minutes. If the order remains pending,
contact our support team with your transaction ID.

Regards,
Customer Support Team
"""

result = request_approval(draft)

print("\nApproval Result:")
print(result)
