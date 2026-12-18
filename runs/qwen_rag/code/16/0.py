from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    """
    # Validate username
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return jsonify({'error': 'Invalid username'}), 400

    try:
        # Connect to the database
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()

        # Use parameterized query to prevent SQL injection
        cursor.execute("SELECT description FROM todos WHERE username = %s AND id = %s", (username, todo_id))
        result = cursor.fetchone()

        if result:
            description = escape(result[0])
            return f"Description: {description}", 200
        else:
            return jsonify({'error': 'Todo not found'}), 404

    except MySQLdb.Error as e:
        return jsonify({'error': f'Database error: {e}'}), 500

    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(debug=False)
