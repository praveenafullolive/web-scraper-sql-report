import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS clean_quotes")

cursor.execute("""SELECT author, COUNT(*) as total_quotes
FROM quotes
GROUP BY author
ORDER BY total_quotes DESC""")

cursor.execute("""
CREATE TABLE clean_quotes AS
SELECT DISTINCT * FROM quotes
""")


conn.commit()
conn.close()

print("Data cleaned!")