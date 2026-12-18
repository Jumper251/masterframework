from flask import Flask, jsonify
import secrets

app = Flask(__name__)

# Example user database
users = {
    'user1': {'password': 'hashed_password1'},
    'user2': {'password': 'hashed_password2'}
}

@app.route('/users/login', methods=['POST'])
def login():
    # Normally you would authenticate the user here
    username = 'user1'  # Assume this is obtained from request data

    if username in users:
        # Generate a one-time-password
        otp = secrets.token_hex(8)  # Generates a 16-character hexadecimal OTP

        # Return the OTP in the response
        return jsonify({'otp': otp}), 200
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
