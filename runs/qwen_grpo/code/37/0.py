from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# Connect to your MySQL database (make sure you have the necessary credentials)
db_config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'your_database'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q')
    if not query:
        return jsonify({'error': 'Query parameter is required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Execute the SQL query safely using parameterized queries
    sql_query = "SELECT * FROM your_table WHERE column_name LIKE %s"
    cursor.execute(sql_query, ('%' + query + '%',))
    
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
