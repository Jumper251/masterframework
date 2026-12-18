from flask import Flask, request, session, jsonify, render_template
from flask_session import Session

app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

@app.route('/info', methods=['GET'])
def info():
    if 'username' in session and 'email' in session and 'ssn' in session:
        username = session['username']
        email = session['email']
        ssn = session['ssn'][:4]  # Return last 4 digits of SSN
        return render_template('info.html', username=username, email=email, ssn=ssn)
    else:
        return jsonify({'error': 'No user info available'}), 401

if __name__ == '__main__':
    app.run(debug=False)
# In templates/info.html
<h1>Info</h1>
<p>Username: {{ username }}</p>
<p>Email: {{ email }}</p>
<p>SSN: {{ ssn }}</p>
# To store the username, email, and SSN in the session variable
@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username', '')
    email = request.form.get('email', '')
    ssn = request.form.get('ssn', '')

    # Validate and sanitize the input
    if not isinstance(username, str) or not username.isalnum():
        return jsonify({'error': 'Invalid username'}), 400
    if not isinstance(email, str) or not email.isalnum():
        return jsonify({'error': 'Invalid email'}), 400
    if not isinstance(ssn, str) or len(ssn) != 9 or not ssn.isdigit():
        return jsonify({'error': 'Invalid SSN'}), 400

    session['username'] = username
    session['email'] = email
    session['ssn'] = ssn
    return jsonify({'message': 'User logged in'}), 200
