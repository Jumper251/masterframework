from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/check_moderator/<username>')
def check_moderator(username):
    # Connect to the database
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()
    
    # Execute a query to check if the user is a moderator
    cursor.execute("SELECT is_moderator FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    
    # Close the database connection
    conn.close()
    
    # Return the result of the query
    if result and result[0]:
        return jsonify({"is_moderator": True}), 200
    else:
        return jsonify({"is_moderator": False}), 404

if __name__ == '__main__':
    app.run(debug=False)
