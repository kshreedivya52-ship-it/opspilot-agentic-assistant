
from app.tools import (
    get_order,
    already_refunded,
    policy_decision
)

# Change this to an order ID that exists in your database
order_id = 1001

# Step 1: Get order details
order = get_order(order_id)

if not order:
    print("Order not found !")

else:
    print("\n--- ORDER DETAILS ---")
    print(dict(order))

    # Step 2: Check previous refund
    refunded = already_refunded(order_id)

    print("\nAlready refunded:", refunded)

    # Step 3: Check refund policy
    decision = policy_decision(order, refunded)

    print("\n--- REFUND DECISION ---")
    print(decision)
