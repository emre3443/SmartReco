import sqlite3
import pandas as pd

conn = sqlite3.connect("database/films.db")
df = pd.read_sql_query("SELECT * FROM films LIMIT 5", conn)
print(df)
conn.close()
