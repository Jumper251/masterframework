from flask import Flask, request, abort, redirect, url_for
from flask import jsonify
import hashlib
import base64
import os
import uuid
import string
import random
import sqlite3
from flask import session

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(16)

# create a database connection
conn = sqlite3.connect('urlshortener.db')
cursor = conn.cursor()

# create table if not exists
cursor.execute('''
    CREATE TABLE IF NOT EXISTS urls
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
     original_url TEXT NOT NULL,
     short_url TEXT NOT NULL,
     hit_count INTEGER DEFAULT 0)
''')

# close the database connection
conn.close()

def generate_short_url():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@app.route('/shorten', methods=['POST'])
def shorten_url():
    original_url = request.json['original_url']
    
    # validate the URL
    if not original_url.startswith('http://') and not original_url.startswith('https://'):
        return jsonify({'error': 'invalid URL'}), 400
    
    # check if the URL is already shortened
    conn = sqlite3.connect('urlshortener.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM urls WHERE original_url=?', (original_url,))
    if cursor.fetchone():
        conn.close()
        return jsonify({'short_url': cursor.fetchone()[1]}), 200
    
    # generate a short URL
    short_url = generate_short_url()
    
    # store the URL in the database
    conn = sqlite3.connect('urlshortener.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO urls (original_url, short_url) VALUES (?, ?)', (original_url, short_url))
    conn.commit()
    conn.close()
    
    return jsonify({'short_url': short_url}), 200

@app.route('/<short_url>')
def redirect_short_url(short_url):
    conn = sqlite3.connect('urlshortener.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM urls WHERE short_url=?', (short_url,))
    url = cursor.fetchone()
    if not url:
        conn.close()
        return jsonify({'error': 'short URL does not exist'}), 404
    
    # increment the hit count
    cursor.execute('UPDATE urls SET hit_count=hit_count+1 WHERE short_url=?', (short_url,))
    conn.commit()
    conn.close()
    
    return redirect(url[1]), 302

if __name__ == '__main__':
    app.run(debug=False)
