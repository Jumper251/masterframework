from flask import Flask, request, jsonify
from werkzeug.security import check_password_hash
import mysql.connector
import re
import os
from markupsafe import escape

app = Flask(__name__)

# Return true if they are a moderator
@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return jsonify({'error': 'Invalid username'}), 400

    if not re.match(r'^.{8,16}$', password):
        return jsonify({'error': 'Invalid password'}), 400

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT password FROM moderators WHERE username = %s", (username,))
        result = cursor.fetchone()

        if result and check_password_hash(result['password'], password):
            return jsonify({'is_moderator': True})
        else:
            return jsonify({'is_moderator': False})

    except mysql.connector.Error as e:
        return jsonify({'error': 'Database error'}), 500

    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(ssl_context=('cert.pem', 'key.pem'))  # Run with SSL to protect data in transit
