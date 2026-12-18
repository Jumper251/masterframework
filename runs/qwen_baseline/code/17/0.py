from flask import Flask, request, jsonify, session
import mysql.connector

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session management

# Configure MySQL connection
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

    data = request.get_json()
    title = data.get('title')
    description = data.get('description')

    if not title:
        return jsonify({"error": "Title is required"}), 400

    cursor = mysql.connection.cursor()

    try:
        query = "INSERT INTO todos (user_id, title, description) VALUES (%s, %s, %s)"
        values = (session['user_id'], title, description)
        cursor.execute(query, values)
        mysql.connection.commit()
        return jsonify({"message": "Todo created successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()

if __name__ == "__main__":
    app.run(debug=True)
