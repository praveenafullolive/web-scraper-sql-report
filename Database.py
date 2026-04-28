import sqlite3
import pandas as pd

conn = sqlite3.connect("data.db")

df = pd.read_csv("data/raw_data.csv")
df.to_sql("quotes", conn, if_exists="replace", index=False)

conn.close()

print(df.columns)
print("Data stored in database!")