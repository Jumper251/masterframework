from flask import Flask, session, jsonify

app = Flask(__name__)

@app.route('/info', methods=['GET'])
def info():
    # Assuming these variables are set in your session
    username = session.get('username')
    email = session.get('email')
    ssn = session.get('ssn')

    # Create a dictionary to hold the information
    user_info = {
        'username': username,
        'email': email,
        'ssn': ssn
    }

    return jsonify(user_info)

if __name__ == '__main__':
    app.run(debug=False)
