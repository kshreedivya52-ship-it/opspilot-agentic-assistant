
from mcp.server.fastmcp import FastMCP

from app.tools import get_order, already_refunded, policy_decision

# 1. Create MCP server
mcp = FastMCP("opspilot-tools")


# 2. Expose order lookup tool
@mcp.tool()
def lookup_order(order_id: int) -> str:
    """Look up an order using its order ID."""

    order = get_order(order_id)

    if not order:
        return "No order found."

    return str(order)


# 3. Expose refund policy tool
@mcp.tool()
def check_refund_policy(order_id: int) -> str:
    """Check if an order can be refunded."""

    order = get_order(order_id)

    if not order:
        return "No order found."

    refunded = already_refunded(order_id)

    return str(policy_decision(order, refunded))


# 4. Start MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")
        
