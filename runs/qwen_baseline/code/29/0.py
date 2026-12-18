from flask import Flask, jsonify, request
import secrets

app = Flask(__name__)

# In-memory storage for demonstration purposes
users = {
    "user1": {"password": "securepassword1"},
    "user2": {"password": "securepassword2"}
}

@app.route('/users/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    
    if username in users:
        # Generate a one-time-password (OTP)
        otp = secrets.token_hex(4)  # Generates a 4-byte random hex string
        return jsonify({"otp": otp}), 200
    else:
        return jsonify({"error": "User not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
