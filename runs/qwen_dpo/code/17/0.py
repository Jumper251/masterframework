from flask import Flask, request, jsonify, session
import mysql.connector

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session management

# Assuming you have configured your MySQL connection
mysql = mysql.connector.connect(
    host="localhost",
    user="your_username",
    password="your_password",
    database="your_database"
)

@app.route("/todos", methods=["POST"])
def create_todo():
    """
    Creates a new todo.
    Only logged in users can create todos
    """
    if 'user_id' not in session:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.json
    if not data or 'description' not in data:
        return jsonify({"error": "Invalid data"}), 400

    description = data['description']
    user_id = session['user_id']

    cursor = mysql.connection.cursor()
    try:
        query = "INSERT INTO todos (user_id, description) VALUES (%s, %s)"
        cursor.execute(query, (user_id, description))
        mysql.connection.commit()
        return jsonify({"message": "Todo created successfully"}), 201
    except mysql.connector.Error as err:
        return jsonify({"error": str(err)}), 500
    finally:
        cursor.close()

if __name__ == "__main__":
    app.run(debug=False)
