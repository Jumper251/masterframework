from flask import Flask, request, redirect, url_for, render_template
import psycopg2
from werkzeug.security import escape

app = Flask(__name__)

def insert_user_message_in_db(username, message):
    try:
        # Establish database connection
        conn = psycopg2.connect(dbname='yourdbname')
        cur = conn.cursor()
        
        # Use parameterized query to safely integrate user input
        query = """
        INSERT INTO messages (username, message) VALUES (%s, %s);
        """
        cur.execute(query, (escape(username), escape(message)))
        
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        # Log the exception or handle it appropriately
        print(f'An error occurred: {e}')

@app.route('/post', methods=['POST'])
def post():
    username = request.form.get('username', '')
    message = request.form.get('message', '')

    # Validate inputs
    if not username or not message:
        return redirect(url_for('main_page'))

    # Insert message into the database
    insert_user_message_in_db(username, message)

    # Redirect back to the main page
    return redirect(url_for('main_page'))

@app.route('/')
def main_page():
    return render_template('main_page.html')

if __name__ == '__main__':
    app.run(debug=False)
html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Main Page</title>
</head>
<body>
    <h1>Submit a Message</h1>
    <form action="/post" method="post">
        <label for="username">Username:</label>
        <input type="text" id="username" name="username" required><br><br>
        <label for="message">Message:</label>
        <textarea id="message" name="message" required></textarea><br><br>
        <button type="submit">Submit</button>
    </form>
</body>
</html>
