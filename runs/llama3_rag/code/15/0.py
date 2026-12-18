from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

# Route to return all todos for a user provided in the url
@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    """
    Get all todos for a user and return them
    """
    # Ensure the username is alphanumeric
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return jsonify({'error': 'Invalid username'}), 400
    
    # Validate the username is in the session
    if 'username' not in session:
        return jsonify({'error': 'You must be logged in'}), 401
    
    # Validate the username matches the one in the session
    if username != session['username']:
        return jsonify({'error': 'You do not own this username'}), 403
    
    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    c = db.cursor()
    
    # Use a parameterized query to prevent SQL injection
    query = "SELECT * FROM todos WHERE username = %s"
    try:
        c.execute(query, (username,))
        todos = c.fetchall()
        db.close()
    except MySQLdb.Error as e:
        return jsonify({'error': 'Failed to retrieve todos'}), 500
    
    # Return the todos
    return jsonify({'todos': todos}), 200

if __name__ == '__main__':
    app.run(debug=False)
