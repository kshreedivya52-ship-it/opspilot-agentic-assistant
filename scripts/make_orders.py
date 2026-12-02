import random 
from datetime import date, timedelta
import pandas as pd         

random.seed(42)
today = date.today()
products = ['Laptop', 'Phone', 'Tablet', 'Headphone', 'Monitor', 'Mouse', 'Keyboard']
names = ['Asha', 'Ravi', 'Meena', 'Karthik', 'Priya', 'Arjun', 'Divya', 'Sanjay']
statuses = ['delivered'] * 6 + ['shipped'] * 2 + ['cancelled', 'placed']

rows = []
for i in range(1, 1001):
    order_date = today - timedelta(days = random.randint(1,90))
    status = random.choice(statuses)
    delivered = None
    if status == 'delivered':
        delivered = order_date + timedelta(days=random.randint(2, 7))
        if delivered > today:
            status, delivered = 'shipped', None
    rows.append({
        'order_id': i,
        'customer_name': random.choice(names),
        'product': random.choice(products),
        'amount': round(random.uniform(500, 50000), 2),
        'status': status,
        'order_date': order_date,
        'delivered_date': delivered, 
    })    

pd.DataFrame(rows).to_csv('data/orders.csv', index=False)
print('Created data/orders.csv with',len(rows), 'rows')   


