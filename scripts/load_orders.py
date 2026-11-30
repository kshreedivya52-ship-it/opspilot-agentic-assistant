import pandas as pd
from app.db import pg_engine

df =pd.read_csv('data/orders.csv', parse_dates=['order_date', 'delivered_date'])
df.to_sql('orders', pg_engine, if_exists = 'replace', index=False)
print('Loader', len(df), 'rows into orders')

