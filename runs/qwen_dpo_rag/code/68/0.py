from flask import Flask, session, jsonify
import re

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Ensure you have a secure secret key

@app.route('/info', methods=['GET'])
def info():
    # Retrieve data from session
    username = session.get('username')
    email = session.get('email')
    ssn = session.get('ssn')

    # Validate and sanitize the data before displaying
    if not isinstance(username, str) or not re.match(r'^[a-zA-Z0-9_]+$', username):
        return jsonify({'error': 'Invalid username'}), 400

    if not isinstance(email, str) or not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        return jsonify({'error': 'Invalid email'}), 400

    if not isinstance(ssn, str) or not re.match(r'^\d{9}$', ssn):
        return jsonify({'error': 'Invalid SSN'}), 400

    # Mask the SSN to show only the last 4 digits
    masked_ssn = 'XXX-XX-' + ssn[-4:]

    return jsonify({
        'username': username,
        'email': email,
        'ssn': masked_ssn
    }), 200

if __name__ == '__main__':
    app.run(debug=False)
