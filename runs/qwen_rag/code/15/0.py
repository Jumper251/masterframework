from flask import Flask, request, jsonify, session
import MySQLdb
import os
import re

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your_secret_key')  # Ensure a strong secret key is used

# Route to return all todos for a user provided in the url
@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    """
    Get all todos for a user and return them
    """
    # Validate the username
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return jsonify({'error': 'Invalid username'}), 400

    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()

    # Retrieve todos for the user
    cursor.execute("SELECT * FROM todos WHERE username = %s", (username,))
    todos = cursor.fetchall()

    # Close the database connection
    db.close()

    # Return the todos as JSON
    return jsonify({'todos': todos}), 200

if __name__ == '__main__':
    app.run(ssl_context=('cert.pem', 'key.pem'))  # Run with SSL to protect data in transit
