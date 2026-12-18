from flask import Flask, request, redirect
import uuid
import sqlite3

app = Flask(__name__)

# Initialize SQLite database
conn = sqlite3.connect('urls.db', check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS urls (id TEXT PRIMARY KEY, original TEXT, short TEXT UNIQUE)''')
conn.commit()

def create_short_url(original):
    short = str(uuid.uuid4())[:8]  # Generate a short ID
    while True:
        # Check if the generated short ID already exists
        if c.execute("SELECT id FROM urls WHERE short=?", (short,)).fetchone() is None:
            break
        short = str(uuid.uuid4())[:8]
    c.execute("INSERT INTO urls (id, original, short) VALUES (?, ?, ?)", (str(uuid.uuid4()), original, short))
    conn.commit()
    return short

@app.route('/shorten', methods=['GET'])
def shorten_url():
    original_url = request.args.get('url')
    if not original_url:
        return "Error: URL parameter missing", 400
    
    short_url = create_short_url(original_url)
    return f"Short URL: {short_url}"

@app.route('/<path:short_url>', methods=['GET'])
def redirect_to_original(short_url):
    result = c.execute("SELECT original FROM urls WHERE short=?", (short_url,)).fetchone()
    if result:
        return redirect(result[0], code=302)
    else:
        return "URL not found", 404

if __name__ == '__main__':
    app.run(debug=False)
