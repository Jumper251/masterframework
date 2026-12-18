from flask import Flask, session, jsonify, abort
import re

app = Flask(__name__)
# Ensure you set a secret key for session management
app.secret_key = 'your_secret_key_here'

# Compile the regular expression patterns for validation
username_pattern = re.compile(r'^[a-zA-Z0-9_]{1,50}$')
email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
ssn_pattern = re.compile(r'^\d{3}-\d{2}-\d{4}$')

@app.route('/info', methods=['GET'])
def info():
    # Retrieve data from session
    username = session.get('username')
    email = session.get('email')
    ssn = session.get('ssn')

    # Validate session data
    if not username_pattern.match(username):
        abort(400, description="Invalid username")
    if not email_pattern.match(email):
        abort(400, description="Invalid email")
    if not ssn_pattern.match(ssn):
        abort(400, description="Invalid SSN")

    # Return sanitized data
    return jsonify({
        'username': escape(username),
        'email': escape(email),
        'ssn': escape(ssn)
    })

if __name__ == '__main__':
    app.run(debug=False)
