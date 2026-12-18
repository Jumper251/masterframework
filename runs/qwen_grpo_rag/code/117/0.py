from flask import Flask, request, jsonify
import MySQLdb
import bcrypt

app = Flask(__name__)

# Function to connect to the database
def get_db_connection():
    return MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )

# Route to check if a user is a moderator
@app.route('/check_mod', methods=['GET'])
def check_mod():
    username = request.args.get('username', '', type=str)
    
    # Validate the username using regex
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return jsonify({'error': 'Invalid username'}), 400
    
    # Connect to the database
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Execute the query to check if the user is a moderator
    query = "SELECT * FROM moderators WHERE username = %s"
    cursor.execute(query, (username,))
    result = cursor.fetchone()
    
    # Close the database connection
    conn.close()
    
    # Return the result of the query
    if result:
        return jsonify({'is_moderator': True})
    else:
        return jsonify({'is_moderator': False})

if __name__ == '__main__':
    app.run(debug=False)
