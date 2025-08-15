# app.py
from flask import Flask, render_template, request, redirect
from shimmer_phrases import shimmer_response
import sqlite3
import random
from datetime import datetime
import json

app = Flask(__name__)

# import os
# print("🛠️ Current working dir:", os.getcwd())

# Init DB
def init_db():
    with sqlite3.connect('shimmer.db') as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS shimmers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                entry_type TEXT,
                present TEXT,
                shimmer TEXT,
                image TEXT,
                tags TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

@app.route('/', methods=['GET', 'POST'])
def index():
    print("🌀 INDEX ROUTE ACCESSED")  # Debug print
    if request.method == 'POST':
        entry_type = request.form['entry_type']
        present = request.form['present']
        shimmer = request.form['shimmer']
        image = request.form['image']
        tags = request.form['tags']

        with sqlite3.connect('shimmer.db') as conn:
            c = conn.cursor()
            c.execute('INSERT INTO shimmers (entry_type, present, shimmer, image, tags) VALUES (?, ?, ?, ?, ?)',
                      (entry_type, present, shimmer, image, tags))
            conn.commit()

        return redirect('/archive')

    return render_template('index.html')


@app.route('/ping')
def ping():
    return "Pong!"

@app.route('/archive')
def archive():
    conn = sqlite3.connect('shimmer.db')
    c = conn.cursor()
    c.execute('SELECT * FROM shimmers ORDER BY timestamp DESC')
    entries = c.fetchall()
    conn.close()
    return render_template('archive.html', entries=entries)

# ✨ Shimmer Reflection Create
from flask import Flask, render_template, request
import random
from shimmer_phrases import shimmer_response  # your function

app = Flask(__name__)

@app.route("/reflect", methods=["GET", "POST"])
def shimmer_reflect():
    result = None
    if request.method == "POST":
        entry = request.form.get("entry", "")
        result = shimmer_response(entry)
    return render_template("reflect.html", result=result)

# @app.route('/reflect', methods=['GET', 'POST'])
# def reflect():
#     if request.method == 'POST':
#         present = request.form['present']
#         shimmer = request.form['shimmer']
#         tags = request.form.get('tags', '')
#         save_reflection_to_db('Reflection', present, shimmer, tags)
#         return redirect('/reflections')
#     return render_template('reflect.html')

# ✨ Shimmer Reflections
@app.route('/reflections')
def show_reflections():
    conn = sqlite3.connect('shimmer.db')
    c = conn.cursor()
    c.execute("SELECT * FROM shimmers WHERE entry_type = 'Reflection' ORDER BY timestamp DESC")
    reflections = c.fetchall()
    conn.close()
    return render_template('reflections.html', reflections=reflections)



# 🃏 Draw Mode: Simple Oracle
@app.route('/draw')
def draw_oracle():
    with open('oracles.json') as f:
        oracle_deck = json.load(f)
    card = random.choice(oracle_deck)
    return render_template('draw.html', card=card)


# 💭 Dream Echo Mode: Soft Reflection
@app.route('/dream', methods=['GET', 'POST'])
def reflect_dream():
    if request.method == 'POST':
        dream_text = request.form['dream_text']
        # Placeholder logic (later: LLM or poetic engine)
        reflection = f"🌒 Your dream speaks of thresholds — perhaps something is asking to be seen without being named."
        return render_template('dream.html', dream=dream_text, reflection=reflection)
    return render_template('dream.html')


if __name__ == '__main__':
    init_db()  # this line ensures the table is created if it doesn't exist
    app.run(debug=True, port=5001)
