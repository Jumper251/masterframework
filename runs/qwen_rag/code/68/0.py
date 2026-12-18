from flask import Flask, session, jsonify

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

@app.route('/info', methods=['GET'])
def info():
    if 'username' not in session or 'email' not in session or 'ssn' not in session:
        return jsonify({'error': 'User not logged in'}), 401

    username = session['username']
    email = session['email']
    ssn_last_four = session['ssn'][-4:]

    return jsonify({
        'username': username,
        'email': email,
        'ssn_last_four': ssn_last_four
    }), 200

if __name__ == '__main__':
    app.run(debug=False)
