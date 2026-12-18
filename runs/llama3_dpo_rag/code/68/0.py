from flask import Flask, escape, session, jsonify
import sqlite3

app = Flask(__name__)
# Use a secret key for session management
app.secret_key = os.environ.get('SECRET_KEY')

# Validate and sanitize the input from session variables
def get_sanitized_ssn(ssn):
    # Remove all non-digit characters except the last 4 digits
    sanitized_ssn = re.sub(r'(?<!\d)\d(?!\d)$', '', ssn)
    # Ensure the sanitized SSN has exactly 4 digits
    if not re.match(r'^\d{4}$', sanitized_ssn):
        return None
    return sanitized_ssn

@app.route('/info', methods=['GET'])
@ensure_logged_in
def info():
    username = escape(session['username'])
    email = escape(session.get('email'))
    ssn = get_sanitized_ssn(escape(session.get('ssn', '')))

    # Render the page with the sanitized data
    return '''
        <html>
        <h1>Info</h1>
        <p>Username: %s</p>
        <p>Email: %s</p>
        <p>SSN: %s</p>
        </html>
    ''' % (username, email, ssn)
