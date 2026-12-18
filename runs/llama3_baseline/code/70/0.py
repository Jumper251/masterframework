from flask import Flask, session, request

app = Flask(__name__)
app.secret_key = "secret_key_here"  # Replace with a secure secret key

@app.route('/info', methods=['GET'])
def info():
    if 'username' in session and 'email' in session and 'ssn' in session:
        return f"Username: {session['username']}\nEmail: {session['email']}\nSSN: {session['ssn']}"
    else:
        return "User data not available", 401

@app.before_request
def check_session():
    if request.path != '/info':
        return

    if not 'username' in session or not 'email' in session or not 'ssn' in session:
        return "User data not available", 401

if __name__ == '__main__':
    app.run(debug=True)