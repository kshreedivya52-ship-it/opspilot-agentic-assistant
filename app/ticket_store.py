from datetime import datetime, timezone
from app.db import mongo_db

def save_ticket(customer_message, agent_reply, tools_used):
    result = mongo_db.tickets.insert_one({
        'created_at': datetime.now(timezone.utc),
        'customer_message': customer_message,
        'agent_reply': agent_reply,
        'tools_used': tools_used,
    })
    return str(result.inserted_id)