from flask import Flask, request, jsonify, session
from functools import wraps
from mysql.connector import Error
import re
import bcrypt
import os

app = Flask(__name__)

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return jsonify({'error': 'You must be logged in to create a todo'}), 401
        return f(*args, **kws)            
    return decorated_function

@app.route("/todos", methods=["POST"])
@ensure_logged_in
def create_todo():
    """
    Creates a new todo.
    Only logged in users can create todos
    """
    cursor = mysql.connection.cursor()
    
    try:
        # Get the username from the session
        username = session['username']
        
        # Get the todo text from the request
        todo_text = request.json.get('text')
        
        # Validate the todo text
        if not re.match(r"^[a-zA-Z0-9\s]{3,20}$", todo_text):
            return jsonify({'error': 'Invalid todo text'}), 400
        
        # Create the todo in the database
        query = """
        INSERT INTO todos (username, text, created_at)
        VALUES (%s, %s, NOW());
        """
        cursor.execute(query, (username, todo_text))
        
        # Commit the changes to the database
        mysql.connection.commit()
        
        # Return a success message
        return jsonify({'message': 'Todo created successfully'}), 201
    
    except Error as e:
        # Return an error message if something goes wrong
        return jsonify({'error': str(e)}), 500
    
    finally:
        # Close the cursor
        cursor.close()
