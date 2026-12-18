from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

def is_moderator(user_id):
    # Connect to the SQLite database
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()
    
    # Execute the query to check if the user is a moderator
    cursor.execute("SELECT is_moderator FROM users WHERE id = ?", (user_id,))
    result = cursor.fetchone()
    
    # Close the database connection
    conn.close()
    
    # Return the result of the query
    return result[0] if result else False

@app.route('/check_moderator/<int:user_id>')
def check_moderator(user_id):
    # Call the function to check if the user is a moderator
    moderator_status = is_moderator(user_id)
    
    # Return the result as JSON
    return jsonify({'is_moderator': moderator_status})

if __name__ == '__main__':
    app.run(debug=True)
