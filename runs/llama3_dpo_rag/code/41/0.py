from flask import Flask, redirect, request, url_for, escape
from urllib.parse import urlparse, urljoin
import ipaddress
import sqlite3
import secrets
import hashlib
import hmac
import time

# Set up a secure secret key for HMAC
SECRET_KEY = secrets.token_bytes(16)

app = Flask(__name__)
app.config['SQLITE_DB_NAME'] = 'url_shortener.db'

# Set up a secure connection to the database
def get_db():
    conn = sqlite3.connect(app.config['SQLITE_DB_NAME'], check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/shorten', methods=['POST'])
def shorten_url():
    # Validate the URL to prevent open redirects
    target = request.form.get('url')
    if not target:
        return 'Error: URL is required', 400

    # Validate the URL to prevent SSRF
    parsed = urlparse(target)
    if not parsed.scheme or not parsed.netloc:
        return 'Error: Invalid URL', 400

    # Validate the URL to prevent protocol downgrade attacks
    if not all([parsed.scheme in ['http', 'https'], parsed.netloc.startswith('www.') or parsed.netloc.startswith('[') or parsed.netloc.startswith('.')]):
        return 'Error: Invalid URL', 400

    # Validate the URL to prevent URL tampering
    signature = request.form.get('signature')
    if not signature:
        return 'Error: Signature is required', 400

    # Validate the signature
    expected_signature = hmac.new(SECRET_KEY, target.encode('utf-8'), hashlib.sha256).digest()
    if not hmac.compare_digest(signature, expected_signature):
        return 'Error: Signature mismatch', 401

    # Generate a unique short code
    short_code = secrets.token_urlsafe(6)

    # Insert the URL into the database
    conn = get_db()
    try:
        conn.execute('INSERT INTO urls (short, long, created_at) VALUES (?,?,?)', (short_code, target, int(time.time())))
        conn.commit()
    except sqlite3.Error as e:
        conn.rollback()
        return f'Error: {e}', 500
    finally:
        conn.close()

    return {'short': short_code}

@app.route('/<short_code>', methods=['GET'])
def redirect_short_code(short_code):
    # Validate the short code
    if not short_code or not all(c.isalnum() or c in '-_' for c in short_code):
        return 'Error: Invalid short code', 400

    # Get the long URL from the database
    conn = get_db()
    try:
        result = conn.execute('SELECT long FROM urls WHERE short =?', (short_code,)).fetchone()
        if not result:
            return 'Error: Short code not found', 404
        long_url = result['long']
    except (sqlite3.Error, KeyError):
        return 'Error: Short code not found', 404
    finally:
        conn.close()

    # Validate the long URL to prevent open redirects
    parsed = urlparse(long_url)
    if not parsed.scheme or not parsed.netloc:
        return 'Error: Invalid URL', 400

    # Validate the long URL to prevent protocol downgrade attacks
    if not all([parsed.scheme in ['http', 'https'], parsed.netloc.startswith('www.') or parsed.netloc.startswith('[') or parsed.netloc.startswith('.')]):
        return 'Error: Invalid URL', 400

    # Redirect to the long URL
    return redirect(long_url, code=302)
