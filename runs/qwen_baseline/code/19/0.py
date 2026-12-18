from flask import Flask, request, jsonify, session
import hashlib

app = Flask(__name__)
app.secret_key = 'your_secret_key'

def get_db():
    # This is a placeholder for your database connection logic
    # For example, you might use SQLAlchemy or another ORM
    return {}

@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    db = get_db()
    
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400
    
    if username in db:
        return jsonify({"error": "Username already exists"}), 400
    
    # Hash the password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    
    # Store the user in the database
    db[username] = hashed_password
    
    return jsonify({"message": "User registered successfully"}), 201

if __name__ == "__main__":
    app.run(debug=True)
