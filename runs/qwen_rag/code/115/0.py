from flask import Flask, request, abort
import re
import MySQLdb
from werkzeug.security import check_password_hash

app = Flask(__name__)

# Compile the regular expression pattern for username validation
username_pattern = re.compile(r'^[a-zA-Z0-9]+$')

# Function to check if the user is a moderator
@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')

    # Validate the username
    if not username or not username_pattern.match(username):
        abort(400, description="Invalid username")

    # Connect to the database
    try:
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()

        # Check if the user is a moderator
        cursor.execute("SELECT password_hash FROM moderators WHERE username = %s", (username,))
        result = cursor.fetchone()

        if result and check_password_hash(result[0], password):
            return 'true'
        else:
            abort(401, description="Unauthorized")

    except MySQLdb.Error as e:
        app.logger.error(f"Database error: {e}")
        abort(500, description="Internal Server Error")

    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(debug=False)
