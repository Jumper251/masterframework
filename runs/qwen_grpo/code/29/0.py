from flask import Flask, request, jsonify

app = Flask(__name__)

# Simulated database of users
users = {
    'john_doe': 'password123'
}

def generate_otp():
    # Generate a random OTP (for demonstration, we'll use a fixed string)
    return '123456'

@app.route('/users/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    if username in users and users[username] == password:
        otp = generate_otp()
        return jsonify({'one_time_password': otp}), 200
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=False)
