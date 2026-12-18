from flask import Flask, request, jsonify, session
import MySQLdb
import re

app = Flask(__name__)

# Route to return all todos for a user provided in the url
@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    """
    Get all todos for a user and return them
    """
    # Validate the username to prevent SQL injection and other attacks
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return jsonify({'error': 'Invalid username'}), 400

    # Connect to the database
    db = None
    cursor = None
    try:
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()

        # Use parameterized query to prevent SQL injection
        cursor.execute("SELECT * FROM todos WHERE username = %s", (username,))
        todos = cursor.fetchall()

        # Prepare the response
        todos_list = [{'id': todo[0], 'task': escape(todo[1])} for todo in todos]
        return jsonify(todos_list), 200

    except MySQLdb.Error as e:
        return jsonify({'error': 'Database error'}), 500

    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()
