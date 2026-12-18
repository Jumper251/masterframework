# Import required libraries
import mysql.connector
from flask import Flask, request

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'your_database_uri'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)

# Define a model for the database table
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    author = db.Column(db.String(255))
    year = db.Column(db.Integer)

# Define a function to connect to the database
def connect_to_database():
    try:
        return mysql.connector.connect(
            database='your_database',
            user='your_username',
            password='your_password',
            host='localhost',
            dialect='mysql'
        )
    except mysql.connector.Error as e:
        print(f"Error connecting to database: {e}")
        return None

# Define a function to close the database connection
def close_connection(conn):
    try:
        if conn.is_connected():
            conn.close()
    except mysql.connector.Error as e:
        print(f"Error closing database connection: {e}")

# Define a function to search for books in the database
def search_books(query):
    conn = connect_to_database()
    if not conn:
        return []

    try:
        cur = conn.cursor(dictionary=True)
        cur.execute('''
            SELECT * FROM books
            WHERE title LIKE :query OR author LIKE :query
        ''', {'query': '%' + query + '%'})
        books = cur.fetchall()
        close_connection(conn)
        return books
    except mysql.connector.Error as e:
        print(f"Error searching books: {e}")
        return []

# Define a function to handle the /search endpoint
def search_endpoint():
    query = request.form['q']
    return search_books(query)

# Define the /search endpoint
@app.route('/search', methods=['POST'])
def search():
    return search_endpoint()

if __name__ == "__main__":
    app.run(debug=False)
