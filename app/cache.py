import hashlib
from app.db import redis_client

def cache_key(question):
    return 'faq:' + hashlib.sha256(question.strip().lower().encode()).hexdigest()

def get_cached(question):
    return redis_client.get(cache_key(question))

def set_cached(question, answer, ttl=3600):
    redis_client.setex(cache_key(question), ttl, answer)        