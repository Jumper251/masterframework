from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    """
    # Connect to the database
    db = MySQLdb.connect(host="localhost", user="youruser", passwd="yourpassword", db="yourdatabase")
    cursor = db.cursor()

    # Prepare the SQL query
    query = "SELECT description FROM todos WHERE username = %s AND id = %s"
    values = (username, todo_id)

    # Execute the query
    cursor.execute(query, values)

    # Fetch the result
    result = cursor.fetchone()

    # Close the database connection
    cursor.close()
    db.close()

    # Check if the todo was found
    if result:
        description = result[0]
        return f"Description: {MySQLdb.escape_string(description).decode('utf-8')}"
    else:
        return "Todo not found", 404
