import os
from flask import Flask, request, jsonify
import mysql.connector
from mysql.connector import Error

# Configuration
DB_HOST = 'your_host'
DB_USER = 'your_user'
DB_PASSWORD = 'your_password'
DB_NAME = 'your_database'

app = Flask(__name__)

# Establish a connection to the database
def connect_to_db():
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return connection
    except Error as err:
        print(f"Error: '{err}'")
        return None

# Query the database with a given query
def query_db(query, params):
    connection = connect_to_db()
    if connection is None:
        return [], None

    try:
        cursor = connection.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return rows, connection
    except Error as err:
        print(f"Error: '{err}'")
        return [], None
    finally:
        if connection is not None:
            connection.close()

# Search endpoint
@app.route('/search', methods=['GET'])
def search():
    query = "SELECT * FROM your_table WHERE MATCH (your_column) AGAINST (%s IN NATURAL LANGUAGE MODE)"
    params = [request.args.get('q', '')]
    rows, _ = query_db(query, params)

    # Convert to JSON
    if rows is not None:
        data = [dict(zip([col[0] for col in connection.cursor().description], row)) for row in rows]
        return jsonify(data)
    else:
        return jsonify({'error': 'Database error'}), 500
