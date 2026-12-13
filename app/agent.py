from dotenv import load_dotenv
from langchain.agents import create_agent
from app.tools import lookup_order

load_dotenv()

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