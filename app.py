# app.py
from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Init DB
def init_db():
    conn = sqlite3.connect('shimmer.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS entries (
                    id INTEGER PRIMARY KEY,
                    date TEXT,
                    entry_type TEXT,
                    what_is_present TEXT,
                    what_shimmered TEXT,
                    symbol TEXT,
                    tags TEXT
                )''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    data = (
        datetime.now().isoformat(),
        request.form['entry_type'],
        request.form['what_is_present'],
        request.form['what_shimmered'],
        request.form['symbol'],
        request.form['tags']
    )
    conn = sqlite3.connect('shimmer.db')
    c = conn.cursor()
    c.execute("INSERT INTO entries (date, entry_type, what_is_present, what_shimmered, symbol, tags) VALUES (?, ?, ?, ?, ?, ?)", data)
    conn.commit()
    conn.close()
    return redirect('/archive')

@app.route('/archive')
def archive():
    conn = sqlite3.connect('shimmer.db')
    c = conn.cursor()
    c.execute("SELECT * FROM entries ORDER BY date DESC")
    entries = c.fetchall()
    conn.close()
    return render_template('archive.html', entries=entries)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
