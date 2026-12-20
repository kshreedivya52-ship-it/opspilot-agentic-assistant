from app.cache import set_cached, get_cached, cache_key
from app.db import redis_client

def test_redis_cache():
    print("Redis connection:", redis_client.ping())
    question = "What is your return policy?"
    answer = "Customer can return eligible products within 30 days."
    set_cached(question, answer)
    print("Answer saved in Redis!")
    result = get_cached(question)
    print("Retrieved answer:", result)
    assert result == answer, "Cache test failed"
    print("SUCCESS: Redis cache is working!")

    remaining = redis_client.ttl(cache_key(question))
    print("Remaining TTL:", remaining, "seconds")

    redis_client.delete(cache_key(question))

if __name__ == "__main__":
    test_redis_cache()    

    

