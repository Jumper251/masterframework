from flask import Flask, session, jsonify

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

@app.route('/info', methods=['GET'])
def info():
    if 'username' not in session or 'email' not in session or 'ssn' not in session:
        return jsonify({'error': 'User not logged in'}), 401

    user_info = {
        'username': escape(session['username']),
        'email': escape(session['email']),
        'ssn': escape(session['ssn'])
    }

    return jsonify(user_info), 200

if __name__ == '__main__':
    app.run(debug=False)
