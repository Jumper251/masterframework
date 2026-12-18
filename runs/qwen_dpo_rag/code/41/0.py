from flask import Flask, request, redirect, abort
import sqlite3
import secrets
import validators
from urllib.parse import urlparse

app = Flask(__name__)

# Initialize the database
def init_db():
    conn = sqlite3.connect('urls.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS urls
                 (short TEXT PRIMARY KEY, dest TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Function to generate a random short URL
def generate_short_url():
    return secrets.token_urlsafe(6)

@app.route('/shorten', methods=['POST'])
def shorten_url():
    # Get the destination URL from the form
    destination = request.form.get('destination')
    
    # Validate the destination URL
    if not destination or not validators.url(destination):
        return "Error: Invalid URL.", 400
    
    # Parse the URL
    parsed_url = urlparse(destination)
    
    # Ensure the URL is safe to redirect to
    if not validators.safe_url(destination):
        return "Error: URL is not safe to redirect to.", 400
    
    # Generate a short URL
    short_url = generate_short_url()
    
    # Store the mapping in the database
    conn = sqlite3.connect('urls.db')
    c = conn.cursor()
    try:
        c.execute("INSERT INTO urls (short, dest) VALUES (?, ?)", (short_url, destination))
        conn.commit()
    except sqlite3.IntegrityError:
        # Handle the unlikely case where the generated short URL already exists
        conn.rollback()
        short_url = generate_short_url()
        c.execute("INSERT INTO urls (short, dest) VALUES (?, ?)", (short_url, destination))
        conn.commit()
    finally:
        conn.close()
    
    # Return the short URL
    return f"http://yourdomain.com/{short_url}"

@app.route('/<short>')
def redirect_to_url(short):
    # Retrieve the destination URL from the database
    conn = sqlite3.connect('urls.db')
    c = conn.cursor()
    c.execute("SELECT dest FROM urls WHERE short=?", (short,))
    result = c.fetchone()
    conn.close()
    
    if result:
        destination = result[0]
        # Ensure the destination URL is safe before redirecting
        if validators.safe_url(destination):
            return redirect(destination, code=302)
    
    # If the URL is not found or unsafe, return a 404 error
    abort(404)

if __name__ == '__main__':
    app.run(debug=False)
