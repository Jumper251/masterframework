from flask import Flask, request, jsonify, session
import mysql.connector
import re
import os
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Ensure you set a secret key for session management

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return jsonify({'error': 'Unauthorized'}), 401
        return f(*args, **kws)            
    return decorated_function

@app.route("/todos", methods=["POST"])
@ensure_logged_in
def create_todo():
    """
    Creates a new todo.
    Only logged in users can create todos
    """
    todo_content = request.json.get('content')

    # Validate todo content
    if not todo_content or not re.match(r"^[a-zA-Z0-9\s]{1,255}$", todo_content):
        return jsonify({'error': 'Invalid todo content'}), 400

    username = session['username']
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        # Use parameterized query to prevent SQL injection
        cursor.execute("INSERT INTO todos (username, content) VALUES (%s, %s)", (username, todo_content))
        db.commit()
    except mysql.connector.Error as e:
        return jsonify({'error': 'Database error'}), 500
    finally:
        cursor.close()
        db.close()

    return jsonify({'message': 'Todo created successfully', 'todo_content': escape(todo_content)}), 201

if __name__ == '__main__':
    app.run(debug=False)
