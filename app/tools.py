from datetime import datetime
from sqlalchemy import text
from langchain_core.tools import tool
from app.db import pg_engine 

ORDER_SQL = 'SELECT order_id, customer_name, product, amount, status, order_date, delivered_date FROM orders WHERE order_id = :id'

def get_order(order_id):
    with pg_engine.connect() as conn:
        return conn.execute(text(ORDER_SQL), {'id': order_id}).mappings().first()

def already_refunded(order_id):
    with pg_engine.connect() as conn:
        n = conn.execute(text('SELECT COUNT(*) FROM refunds WHERE order_id = :id'), {'id': order_id}).scalar()
    return n > 0

def policy_decision(order, refunded):
    if refunded:
        return 'not_eligible: already refunded'
    if order['status'] != 'delivered' or order['delivered_date'] is None:
        return 'not_eligible: order is ' + order['status']
    if (datetime.now() - order['delivered_date']).days > 30:
        return 'not_eligible: outside the 30-day window'
    if order['amount'] > 20000:
        return 'escalate: high-value refund needs a manager'
    return 'eligible'           


@tool
def lookup_order(order_id: int) -> str:
    '''Look up one customer order by its numeric form order ID.'''
    order = get_order(order_id)
    return str(dict(order)) if order else 'No order found with ID' + str(order_id)


@tool 
def check_refund_policy(order_id: int) -> str:
    '''Check if an order can be refunded. Returns eligible, not_eligible or escalate with a reason.'''
    order = get_order(order_id)
    if not order:
        return 'No order found with ID' + str(order_id)
    return policy_decision(order, already_refunded(order_id))


@tool
def issue_refund(order_id: int, reason: str) -> str:
    '''Issue a refund for an eligible order. Requires human approval.'''
    order = get_order(order_id)
    if not order:
        return 'No order found.'
    decision = policy_decision(order, already_refunded(order_id))
    if decision != 'eligible':
        return 'Refund blocked: ' + decision
    with pg_engine.begin() as conn:
        conn.execute(text('INSERT INTO refunds (order_id, amount, reason) VALUES (:o, :a, :r)'),
                     {'o': order_id, 'a': order['amount'], 'r': reason})
    return 'Refund issued for order ' + str(order_id)


        


