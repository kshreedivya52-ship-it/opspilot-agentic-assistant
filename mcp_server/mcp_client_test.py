
import asyncio
import sys
from langchain_mcp_adapters.client import MultiServerMCPClient

async def main():
    client = MultiServerMCPClient(
        {
            "opspilot": {
                "command": sys.executable,
                "args": ["-m" ,"mcp_server.server"],
                "transport": "stdio",
            }   
        }
    )

    tools = await client.get_tools()

    print("AvailableMCP tools:")

    for tool in tools:
        print(tool.name)

    lookup_tool = next(
        tool for tool in tools
        if tool.name == "lookup_order"
    )

    result = await lookup_tool.ainvoke(
        {"order_id": 101}
    )

    print("\nOrder lookup result:")

    print(result)


    refund_tool = next(
        tool for tool in tools
        if tool.name == "check_refund_policy"
    )

    result = await refund_tool.ainvoke(
        {"order_id": 101}
    )

    print("\nRefund policy result:")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())    