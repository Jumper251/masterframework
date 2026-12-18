from flask import Flask, request, redirect, url_for, jsonify
import sqlite3
import string
import random

app = Flask(__name__)

# Initialize the database
def init_db():
    conn = sqlite3.connect('urls.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            short TEXT PRIMARY KEY,
            dest TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Function to generate a short URL
def generate_short_url():
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(6))

# Function to query the database
def query_db(query, args=(), one=False):
    conn = sqlite3.connect('urls.db')
    cur = conn.cursor()
    cur.execute(query, args)
    rv = cur.fetchall()
    conn.close()
    return (rv[0] if rv else None) if one else rv

# Function to get the database connection
def get_db():
    return sqlite3.connect('urls.db')

# Route to create a short URL
@app.route('/shorten', methods=['POST'])
def shorten():
    data = request.json
    if not data or 'url' not in data:
        return jsonify({"error": "Invalid request"}), 400

    original_url = data['url']
    short_url = generate_short_url()

    # Check if the short URL already exists
    while query_db("SELECT * FROM urls WHERE short=?", [short_url]):
        short_url = generate_short_url()

    # Insert the new URL into the database
    conn = get_db()
    conn.execute("INSERT INTO urls (short, dest) VALUES (?, ?)", [short_url, original_url])
    conn.commit()
    conn.close()

    return jsonify({"short_url": short_url}), 201

# Route to redirect to the original URL
@app.route('/<short>', methods=['GET'])
def redirect_to_original(short):
    match = query_db("SELECT dest FROM urls WHERE short=?", [short], one=True)
    if match:
        return redirect(match['dest'], code=302)
    else:
        return jsonify({"error": "No match found"}), 404

if __name__ == '__main__':
    app.run(debug=False, port=5000)
