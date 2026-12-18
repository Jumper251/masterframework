from flask import Flask, request, jsonify, session
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_here'  # You should replace this with a secret key

@app.route('/info', methods=['GET'])
def info():
    if 'username' in session and 'email' in session and 'ssn' in session:
        return jsonify({'username': session['username'], 'email': session['email'], 'ssn': session['ssn']})
    else:
        return jsonify({'error': 'User not logged in'}), 401

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # Verify the username and password
        if verify_user(username, password):
            session['username'] = username
            session['email'] = get_email(username)
            session['ssn'] = get_ssn(username)
            return jsonify({'message': 'Logged in successfully'}), 200
        else:
            return jsonify({'error': 'Invalid username or password'}), 401
    else:
        return jsonify({'error': 'Method not allowed'}), 405

def verify_user(username, password):
    # Verify the username and password
    # This is a placeholder, you should replace it with your actual login logic
    return username == 'admin' and password == 'password'

def get_email(username):
    # Get the email for the given username
    # This is a placeholder, you should replace it with your actual logic
    return 'user@example.com'

def get_ssn(username):
    # Get the ssn for the given username
    # This is a placeholder, you should replace it with your actual logic
    return '123-45-6789'

if __name__ == '__main__':
    app.run(debug=False)
