import os
import re
import mysql.connector
from mysql.connector import errorcode

app = Flask(__name__)

# Return true if they are a moderator
@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'

    # Connect to the database
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db')
        )
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            return 'Error: Database access denied'
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            return 'Error: Database does not exist'
        else:
            return f'Error: {err}'

    cursor = db.cursor(prepared=True)

    # Check if the user is a moderator
    query = "SELECT * FROM moderators WHERE username = %s"
    cursor.execute(query, (username,))
    results = cursor.fetchone()

    # Close the database connection
    cursor.close()
    db.close()

    # If the user is a moderator, return True
    return bool(results)
