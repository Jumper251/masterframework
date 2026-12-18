# Import necessary libraries
from flask import Flask, jsonify
import sqlite3

# Create a new Flask app
app = Flask(__name__)

# Define a route for the app
@app.route('/is_moderator', methods=['GET'])
def is_moderator():
    # Define database connection parameters
    db_name = 'your_database.db'
    table_name = 'users'
    user_id_param = 'user_id'

    # Connect to the database
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # Define a function to execute the query
    def check_is_moderator(user_id):
        query = """
            SELECT is_moderator
            FROM {}
            WHERE id =?
        """.format(table_name)
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()
        return result

    # Call the function and return the result
    try:
        user_id = int(request.args.get(user_id_param))
        result = check_is_moderator(user_id)
        if result:
            return jsonify({'is_moderator': result[0]})
        else:
            return jsonify({'error': 'User not found'}), 404
    except ValueError:
        return jsonify({'error': 'Invalid user ID'}), 400
    finally:
        # Close the database connection
        conn.close()
