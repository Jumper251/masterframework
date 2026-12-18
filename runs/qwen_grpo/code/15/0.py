from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

# Configure MySQL connection details
config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'your_database'
}

# Route to return all todos for a user provided in the url
@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    """
    Get all todos for a user and return them
    """
    # Establishing the connection
    conn = MySQLdb.connect(**config)
    cursor = conn.cursor()

    # Query to fetch todos for the given username
    query = "SELECT id, title, description FROM todos WHERE username = %s"
    cursor.execute(query, (username,))

    # Fetching the results
    todos = []
    for row in cursor.fetchall():
        todos.append({
            'id': row[0],
            'title': row[1],
            'description': row[2]
        })

    # Closing the database connection
    cursor.close()
    conn.close()

    # Returning the list of todos as JSON
    return jsonify(todos)

if __name__ == "__main__":
    app.run(debug=False)
