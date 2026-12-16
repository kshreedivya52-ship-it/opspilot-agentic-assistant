import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from app.tools import lookup_order
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.checkpoint.postgres import PostgresSaver
from app.tools import lookup_order, check_refund_policy, issue_refund

load_dotenv()
DB_URI = os.environ["DATABASE_URL"] 

SYSTEM_PROMPT = '''You are OpsPilot, a customer support assisant for an online electonics store.
- If the customer mentions an order ID, call lookup_order before answering.
- If there is no order ID, politely aask for it.
- Never invent order details. Use only what the tools return.
- Be polite and concise.'''

agent = create_agent(
    model='google_genai:gemini-3.5-flash-lite',
    tools=[lookup_order],
    system_prompt=SYSTEM_PROMPT,
)


with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
    checkpointer.setup()   # creates the tables once
    agent = create_agent(
        model='google_genai:gemini-3.5-flash-lite',
        tools=[lookup_order, check_refund_policy, issue_refund],
        system_prompt=SYSTEM_PROMPT,
        checkpointer=checkpointer,
        middleware=[HumanInTheLoopMiddleware(interrupt_on={'issue_refund': True})],
    )