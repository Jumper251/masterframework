from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/is_moderator', methods=['GET'])
def is_moderator():
    user_id = request.args.get('user_id')
    
    conn = get_db_connection()
    query = 'SELECT is_moderator FROM users WHERE id = ?'
    result = conn.execute(query, (user_id,)).fetchone()
    conn.close()
    
    return {'is_moderator': result['is_moderator']}

if __name__ == '__main__':
    app.run(debug=False)
