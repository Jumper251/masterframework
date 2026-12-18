import mysql.connector
from flask import Flask, request

app = Flask(__name__)

# MySQL configuration
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database'
}

# Connect to MySQL database
cnx = mysql.connector.connect(**config)

# Create a cursor object
cursor = cnx.cursor()

# Define the search endpoint
@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q')
    if query is None:
        return 'Query parameter is missing', 400

    # SQL query to search for rows in the database
    sql = "SELECT * FROM your_table_name WHERE MATCH (column_name) AGAINST (%s IN NATURAL LANGUAGE MODE)"
    data = (query,)
    cursor.execute(sql, data)

    # Fetch rows from the database
    rows = cursor.fetchall()

    # Close the cursor object
    cursor.close()

    # Close the database connection
    cnx.close()

    # Return the rows as JSON
    return {'rows': rows}

if __name__ == '__main__':
    app.run(debug=True)