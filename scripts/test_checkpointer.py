import os 
from dotenv import load_dotenv
from langgraph.checkpoint.postgres import PostgresSaver

load_dotenv()

DB_URI = os.getenv("DB_URI")

if not DB_URI:
    raise ValueError("DB_URI is missing from .env")

# Connect to PostgreSQL and set up checkpoint tables
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
    print("""PostgreSQL connection successful!
    Checkpoint tables are ready!""")
    checkpointer.setup()
   