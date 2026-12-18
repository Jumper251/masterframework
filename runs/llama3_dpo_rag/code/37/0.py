# Import the necessary libraries, using parameterized queries to prevent SQL injection
from flask import Flask, request
import mysql.connector
from mysql.connector import errorcode
from mysql.connector.pooling import MySQLConnectionPool
from html import escape

# Create a connection pool to the database
config = {
    'user': 'username',
    'password': 'password',
    'host': 'localhost',
    'database': 'database',
    'raise_on_warnings': True
}
pool = MySQLConnectionPool(
    pool_name="my_pool",
    pool_size=10,
    **config
)

app = Flask(__name__)

# Use a parameterized query to prevent SQL injection
@app.route('/search', methods=['GET'])
def search():
    try:
        # Get the query from the request, and escape it to prevent XSS
        query = escape(request.args.get('q', ''))

        # Use a parameterized query to prevent SQL injection
        with pool.get_connection() as conn:
            cursor = conn.cursor()
            query_sql = "SELECT * FROM table_name WHERE column_name LIKE %s"
            cursor.execute(query_sql, (f"%{query}%",))
            results = cursor.fetchall()

        # Return the results as a JSON response
        return {'results': results}
    except mysql.connector.Error as err:
        # Handle any database errors
        if err.errno == errorcode.ER_ACCESS_DENIED_NO_PASSWORD_SPECIFIED:
            return "Error: Access denied", 401
        else:
            return "Error: Database error", 500
