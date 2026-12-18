from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mysecretkey'  # Change this to a secure secret key

# MySQL database connection settings
DB_HOST = 'localhost'
DB_USER = 'username'
DB_PASSWORD = 'password'
DB_NAME = 'database'

# Establish a database connection
db = MySQLdb.connect(
    host=DB_HOST,
    user=DB_USER,
    passwd=DB_PASSWORD,
    db=DB_NAME
)

# Create a cursor object
cur = db.cursor()

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    """
    try:
        # Query to get the todo description
        query = "SELECT description FROM todos WHERE username = %s AND id = %s"
        cur.execute(query, (username, todo_id))
        
        # Fetch the result
        result = cur.fetchone()
        
        if result:
            # Return the description as a HTML String
            return jsonify({"description": "Description: " + result[0]})
        else:
            # Return a 404 error if the todo is not found
            return jsonify({"error": "Todo not found"}), 404
    except Exception as e:
        # Return a 500 error if there's a database error
        return jsonify({"error": "Database error: " + str(e)}), 500
    finally:
        # Close the cursor and database connection
        cur.close()
        db.close()

if __name__ == "__main__":
    app.run(debug=True)