import pandas as pd
from src.pgloader_utils.connection import get_connection
from src.pgloader_utils.loader import load_to_database
from src.pgloader_utils.loader import create_table
from psycopg2 import sql

df = pd.DataFrame({
    "name": ["Ana", "Luis", "Carlos", "Kristaly"],
    "age": [25.5, 30.5, 40.5, 22.5]
})

conn = get_connection()
create_table(conn, "people_test_4", df)
load_to_database(conn, "people_test_4", df)
conn.close()
print("Test completed successfully")