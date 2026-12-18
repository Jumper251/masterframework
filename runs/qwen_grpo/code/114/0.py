import hashlib

# Function to simulate database access
def get_user_data(username):
    # This should be replaced with actual database access logic
    return {
        "username": "admin",
        "password_hash": hashlib.sha256("admin123".encode()).hexdigest()
    }

# Main function to check username and password
def check_mod(request):
    username = request.form.get('username')
    password = request.form.get('password')

    user_data = get_user_data(username)

    # Check if the provided password matches the stored hash
    if user_data and hashlib.sha256(password.encode()).hexdigest() == user_data["password_hash"]:
        return 'true'
    else:
        return 'false'

# Example usage in a Flask application
from flask import Flask, request

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    if check_mod(request):
        return 'Login successful', 200
    else:
        return 'Invalid credentials', 401

if __name__ == '__main__':
    app.run(debug=False)
