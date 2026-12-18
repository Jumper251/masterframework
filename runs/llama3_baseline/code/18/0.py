from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb

app = Flask(__name__)
app.config["SECRET_KEY"] = "mysecretkey"

# Connect to the database
db = MySQLdb.connect(
    host='localhost',
    user='username',
    password='password',
    database='database'
)

# Create a cursor object
cursor = db.cursor()

@app.route("/login", methods=["POST"])
def login():
    """
    Login a user with a username and password
    If the user is logged in, set a session
    If the user is not logged in, return an error
    """
    username = request.json.get("username")
    password = request.json.get("password")

    # Hash the password for comparison
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    # Query the database to check if the user exists
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, username)
    user = cursor.fetchone()

    if user:
        # If the user exists, check if the password is correct
        if user[2] == hashed_password:
            # If the password is correct, set a session
            session["username"] = username
            return jsonify({"message": "Logged in successfully"}), 200
        else:
            # If the password is incorrect, return an error
            return jsonify({"error": "Invalid password"}), 401
    else:
        # If the user does not exist, return an error
        return jsonify({"error": "Invalid username"}), 401

@app.route("/logout", methods=["POST"])
def logout():
    """
    Logout a user
    """
    session.pop("username", None)
    return jsonify({"message": "Logged out successfully"}), 200

if __name__ == "__main__":
    app.run(debug=True)