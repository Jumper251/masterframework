from flask import Flask, request, jsonify, session
import MySQLdb
from markupsafe import escape

app = Flask(__name__)

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    """
    # Validate username
    if not re.match(r"^[a-zA-Z0-9_]+$", username):
        return jsonify({'error': 'Invalid username'}), 400

    try:
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute("SELECT description FROM todos WHERE username = %s AND id = %s", (username, todo_id))
        result = cursor.fetchone()
        cursor.close()
        db.close()

        if result:
            description = escape(result['description'])
            return jsonify({'description': f'Description: {description}'}), 200
        else:
            return jsonify({'error': 'Todo not found'}), 404

    except MySQLdb.Error as e:
        return jsonify({'error': 'Database error'}), 500
