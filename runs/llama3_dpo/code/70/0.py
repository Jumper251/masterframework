from flask import Flask, session, escape

app = Flask(__name__)
# For the sake of this example, we'll use a secret key. In a real application, you should generate a secure one.
app.secret_key = 'your_secret_key_here'

@app.route('/info', methods=['GET'])
def info():
    # Use escape to prevent XSS attacks
    return f"Username: {escape(session.get('username'))}, Email: {escape(session.get('email'))}, SSN: {escape(session.get('ssn'))}"
