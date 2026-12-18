from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    """
    # Ensure the user is logged in
    if 'username' not in session:
        return jsonify({'error': 'You must be logged in to access this resource'}), 401

    # Retrieve the user's todos from the database
    conn = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    c = conn.cursor()
    query = "SELECT t.description FROM todos t JOIN users u ON t.user_id = u.id WHERE u.username = %s AND t.id = %s"
    try:
        c.execute(query, (username, todo_id))
        result = c.fetchone()
        if result:
            return jsonify({'description': result[0]}), 200
        else:
            return jsonify({'error': 'Todo not found'}), 404
    except MySQLdb.Error as e:
        return jsonify({'error': 'An error occurred: ' + str(e)}), 500
    finally:
        c.close()
        conn.close()

if __name__ == '__main__':
    app.run(debug=False)
