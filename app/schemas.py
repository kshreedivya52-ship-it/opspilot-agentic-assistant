from numpy import median
from typing import Literal, Optional
from pydantic import BaseModel

class TicketAnalysis(BaseModel):
    category: Literal['order_status', 'refund', 'cancel', 'complaint', 'other']
    priority: Literal['low', 'medium', 'high']
    sentiment: Literal['positive', 'neutral', 'negative']
    order_id: Optional[int] = None
    needs_human: bool = False

class Resolution(BaseModel):
    decision: Literal['reply_only', 'refund', 'deny', 'escalate']
    reply_text: str
    tools_used: list[str]
    
        