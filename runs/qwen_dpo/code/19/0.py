from flask import Flask, request, jsonify, session
import hashlib

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session management

def get_db():
    # This is a placeholder for your database connection logic
    # Replace with actual database connection code
    return {}

@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    db = get_db()
    
    # Get data from request
    username = request.form.get('username')
    password = request.form.get('password')
    
    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400
    
    # Hash the password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    
    # Check if username already exists
    if username in db:
        return jsonify({"error": "Username already exists"}), 409
    
    # Store the new user in the database
    db[username] = hashed_password
    
    # Optionally, you can create a session for the user
    session['username'] = username
    
    return jsonify({"message": "User registered successfully"}), 201

if __name__ == "__main__":
    app.run(debug=False)
