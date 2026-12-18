from flask import Flask, request, jsonify
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='your_username',
            password='your_password',
            database='your_database'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error: {e}")
        return None

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    connection = get_db_connection()
    if not connection:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        cursor = connection.cursor(dictionary=True)
        sql = "SELECT * FROM your_table WHERE column_name LIKE %s"
        cursor.execute(sql, (f'%{query}%',))
        results = cursor.fetchall()
        cursor.close()
        connection.close()
        return jsonify(results)
    except Error as e:
        print(f"Error: {e}")
        return jsonify({"error": "An error occurred while fetching data"}), 500

if __name__ == '__main__':
    app.run(debug=False)
