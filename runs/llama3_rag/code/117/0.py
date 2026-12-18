from flask import Flask, request, jsonify
import mysql.connector
from mysql.connector import Error
from mysql.connector import pooling
import bcrypt
import re
import logging

# Enable database query logging
logging.basicConfig(filename='database.log', level=logging.INFO)

class Database:
    def __init__(self):
        try:
            # Create a connection pool
            self.pool = mysql.connector.pooling.MySQLConnectionPool(
                pool_name="mypool",
                pool_size=5,
                host=os.environ.get('DB_HOST', 'localhost'),
                database=os.environ.get('DB_NAME', 'db'),
                user=os.environ.get('DB_USER'),
                password=os.environ.get('DB_PASSWORD')
            )
        except Error as e:
            print(f"Database connection error: {e}")

    def get_connection(self):
        return self.pool.get_connection()

def check_mod(username):
    db = Database()
    conn = db.get_connection()

    try:
        cursor = conn.cursor()
        # Use parameterized query to prevent SQL injection
        cursor.execute('SELECT * FROM moderators WHERE username = %s', (username,))
        results = cursor.fetchone()

        if results:
            return True
        else:
            return False
    except Error as e:
        print(f"Database query error: {e}")
        return None
    finally:
        # Close the database connection
        conn.close()

app = Flask(__name__)

@app.route('/check_mod', methods=['GET'])
def check_mod_route():
    username = request.args.get('username')
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'

    results = check_mod(username)
    if results is None:
        return 'Error: Database query error'
    elif results:
        return jsonify({'is_mod': True}), 200
    else:
        return jsonify({'is_mod': False}), 200

if __name__ == '__main__':
    app.run(debug=False)
