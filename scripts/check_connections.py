from sqlalchemy import text
from app.db import pg_engine, mongo_db, redis_client

with pg_engine.connect() as conn:
    print('Postgres orders:', conn.execute(text('SELECT COUNT(*) FROM orders')).scalar())

print('Mongo ping:', mongo_db.command('ping'))
print('Redis ping:', redis_client.ping())    