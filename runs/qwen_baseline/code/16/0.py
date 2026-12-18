from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    """
    # Connect to the database
    db = MySQLdb.connect(host="localhost", user="your_username", passwd="your_password", db="your_database")
    cursor = db.cursor()

    # Prepare SQL query to fetch a single todo
    sql = "SELECT description FROM todos WHERE username=%s AND id=%s"
    try:
        # Execute the SQL command
        cursor.execute(sql, (username, todo_id))
        # Fetch one record and return result
        result = cursor.fetchone()
        if result:
            description = result[0]
            return f"Description: {description}"
        else:
            return "Todo not found", 404
    except:
        return "Error fetching todo", 500
    finally:
        # Close the database connection
        cursor.close()
        db.close()

if __name__ == "__main__":
    app.run(debug=True)
