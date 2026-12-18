from flask import Flask, request, jsonify, session
import mysql.connector
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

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
    data = request.json
    title = data.get('title')
    description = data.get('description')

    if not title or not description:
        return jsonify({'error': 'Title and description are required'}), 400

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        username = session['username']
        query = "INSERT INTO Todos (Title, Description, Username) VALUES (%s, %s, %s)"
        values = (title, description, username)
        cursor.execute(query, values)
        db.commit()
        return jsonify({'message': 'Todo created successfully'}), 201
    except mysql.connector.Error as e:
        return jsonify({'error': 'Database error', 'details': str(e)}), 500
    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(debug=False)
