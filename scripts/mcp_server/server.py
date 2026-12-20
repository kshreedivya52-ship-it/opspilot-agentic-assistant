
from mcp.server.fastmcp import FastMCP

from app.tools import (
    get_order,
    already_refunded,
    policy_decision
)

mcp = FastMCP("opspilot-tools")


# Tool 1: Look up an order
@mcp.tool()
def lookup_order(order_id: int) -> str:
    """Find order details using an order ID."""

    order = get_order(order_id)

    if not order:
        return "No order found."

    return str(order)


# Tool 2: Check refund eligibility
@mcp.tool()
def check_refund_policy(order_id: int) -> str:
    """Check whether an order is eligible for a refund."""

    order = get_order(order_id)

    if not order:
        return "No order found."

    refunded = already_refunded(order_id)

    return policy_decision(order, refunded)


if __name__ == "__main__":
    mcp.run(transport="stdio")
       




