from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    # Quotes
    cursor.execute("SELECT * FROM clean_quotes LIMIT 10")
    data = cursor.fetchall()

    # Top authors
    cursor.execute("""
    SELECT author, COUNT(*) 
    FROM clean_quotes 
    GROUP BY author 
    ORDER BY COUNT(*) DESC 
    LIMIT 5
    """)
    top_authors = cursor.fetchall()

    conn.close()

    return render_template("report.html", data=data, top_authors=top_authors)
if __name__ == "__main__":
    app.run(debug=True)