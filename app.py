from flask import Flask, render_template, jsonify
import sqlite3
import requests

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect('quotes.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quotes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Get random quote and save to database
@app.route('/quote')
def get_quote():

    response = requests.get(
        "https://dummyjson.com/quotes/random"
    )

    data = response.json()

    quote = data['quote']
    author = data['author']

    conn = sqlite3.connect('quotes.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO quotes (quote, author) VALUES (?, ?)",
        (quote, author)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "quote": quote,
        "author": author
    })

# Show quote history
@app.route('/history')
def history():

    conn = sqlite3.connect('quotes.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT quote, author FROM quotes ORDER BY id DESC"
    )

    quotes = cursor.fetchall()

    conn.close()

    return jsonify([
        {
            "quote": q[0],
            "author": q[1]
        }
        for q in quotes
    ])

if __name__ == '__main__':
    app.run(debug=True)