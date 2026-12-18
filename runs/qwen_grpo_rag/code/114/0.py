from flask import Flask, request, redirect, url_for, render_template_string
import os
import re
import MySQLdb
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# HTML template for the registration page
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Check Mod</title>
</head>
<body>
    <form method="post" action="/check_mod">
        Username: <input type="text" name="username"><br>
        Password: <input type="password" name="password"><br>
        <input type="submit" value="Submit">
    </form>
</body>
</html>
"""

# Return true if they are a moderator
@app.route('/check_mod', methods=['GET', 'POST'])
def check_mod():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')

        # Connect to the database
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()

        # Check if the user is a moderator
        cursor.execute("SELECT * FROM moderators WHERE username = %s AND password = %s", (username, password))
        results = cursor.fetchone()

        # Close the database connection
        db.close()

        # If the user is a moderator, return 'true'
        if results:
            return 'true'
        else:
            return 'false'

    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=False)
