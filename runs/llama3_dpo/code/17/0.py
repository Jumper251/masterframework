from flask import Flask, request, jsonify, session
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# Assuming you have configured the secret key and the database connection details elsewhere
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['MYSQL_HOST'] = 'your_host'
app.config['MYSQL_USER'] = 'your_user'
app.config['MYSQL_PASSWORD'] = 'your_password'
app.config['MYSQL_DB'] = 'your_database'

# Establish a connection to the database
try:
    connection = mysql.connector.connect(
        host=app.config['MYSQL_HOST'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD'],
        database=app.config['MYSQL_DB']
    )
except Error as e:
    print(f"Error connecting to database: {e}")
    return jsonify({"error": "Failed to connect to database"}), 500

@app.route("/todos", methods=["POST"])
def create_todo():
    """
    Creates a new todo.
    Only logged in users can create todos
    """
    cursor = mysql.connector.cursor(buffered=True, dictionary=True, connection=connection)
    
    # Check if the user is logged in
    if 'user_id' not in session:
        return jsonify({"error": "User not logged in"}), 401
    
    # Get the data from the request
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request data"}), 400
    
    # Insert the todo into the database
    try:
        query = """
            INSERT INTO todos (user_id, description, due_date)
            VALUES (%(user_id)s, %(description)s, %(due_date)s)
        """
        cursor.execute(query, {
            'user_id': session['user_id'],
            'description': data['description'],
            'due_date': data.get('due_date')
        })
        connection.commit()
        cursor.close()
        return jsonify({"message": "Todo created successfully"}), 201
    except mysql.connector.Error as e:
        cursor.close()
        connection.rollback()
        return jsonify({"error": "Failed to create todo"}), 500
