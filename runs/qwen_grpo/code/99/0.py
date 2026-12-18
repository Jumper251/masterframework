from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Create SQLite database and table
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (username TEXT PRIMARY KEY, password TEXT)''')
    conn.commit()
    conn.close()

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data['username']
    password = data['password']

    # Connect to SQLite database
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    
    # Insert user data into the database
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        return jsonify({'message': 'User registered successfully'}), 201
    except Exception as e:
        return str(e), 500
    finally:
        conn.close()

if __name__ == '__main__':
    init_db()
    app.run(debug=False)
