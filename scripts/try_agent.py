from app.agent import agent
from app.ticket_store import save_ticket

def reply_text(message):
    c = message.content
    if isinstance(c, str):
        return c
    return ''.join(b.get('text', '') for b in c if isinstance(b, dict))

question = 'Where is my order 12?'
result = agent.invoke({'messages': [{'role': 'user', 'content': question}]})

for m in result['messages']:
    print(m.type, '|', getattr(m, 'tool_calls', None) or reply_text(m))

tools_used = [tc['name'] for m in result['messages'] for tc in (getattr(m, 'tool_calls', None) or [])]
print('Saved ticket:', save_ticket(question, reply_text(result['messages'][-1]), tools_used))