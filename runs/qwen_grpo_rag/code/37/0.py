from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# Connect to your MySQL database
db = mysql.connector.connect(
    host="your_host",
    user="your_user",
    password="your_password",
    database="your_database"
)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    
    # Sanitize and validate the query properly before executing it
    # This example uses parameterized queries to prevent SQL Injection
    
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT title FROM page WHERE title LIKE %s", ('%' + query + '%',))
    
    result = cursor.fetchall()
    
    cursor.close()
    db.close()
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=False)
