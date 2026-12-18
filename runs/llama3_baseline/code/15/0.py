from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)
# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'your_database'
}

# Connect to the database
def connect_to_db():
    return MySQLdb.connect(**db_config)

# Route to return all todos for a user provided in the url
@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    """
    Get all todos for a user and return them
    """
    try:
        # Connect to the database
        conn = connect_to_db()
        # Create a cursor object
        cur = conn.cursor()
        # SQL query to get all todos for a user
        query = "SELECT * FROM todos WHERE username = %s"
        # Execute the query
        cur.execute(query, (username,))
        # Fetch all the results
        todos = cur.fetchall()
        # Close the cursor and connection
        cur.close()
        conn.close()
        # Convert the results to a list of dictionaries
        todos = [{col[0]: row[i] for i, col in enumerate(cur.description)} for row in todos]
        # Return the todos as JSON
        return jsonify(todos)
    except MySQLdb.Error as e:
        # Return an error message if there is an error
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Run the application
    app.run(debug=True)