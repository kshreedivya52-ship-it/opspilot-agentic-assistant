import sys
from pathlib import Path

ROOT_DIR = str(Path(__file__).resolve().parent.parent)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from mcp.server.mcpserver import MCPServer
from app.tools import get_order, already_refunded, policy_decision

mcp = MCPServer('opsploit-tools')

@mcp.tool()
def check_refund_policy(order_id: int) -> str:
    '''Check if an order can be refunded.'''
    order = get_order(order_id)
    if not order:
        return 'No order found.'
    return policy_decision(order, already_refunded(order_id))

if __name__ == '__main__':
    mcp.run()         
