from flask import Flask, request, redirect, url_for
from flask import render_template

app = Flask(__name__)

# Mock database operations
def insert_user_message_in_db(username, message):
    # Replace this with your actual database operations
    print(f"Inserting message from {username}: {message}")

# Route for the main page
@app.route('/')
def main_page():
    return render_template('main.html')

# Route for submitting a message
@app.route('/post', methods=['POST'])
def post():
    username = request.form['username']
    message = request.form['message']
    insert_user_message_in_db(username, message)
    return redirect(url_for('main_page'))

# Route for the form to submit a message
@app.route('/form', methods=['GET'])
def form():
    return render_template('form.html')

# Now let's create the templates
@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/')
def main_page():
    return render_template('main.html')

# Now let's create the templates
# form.html
"""
<form action="/post" method="post">
    <label for="username">Username:</label><br>
    <input type="text" id="username" name="username" value=""><br>
    <label for="message">Message:</label><br>
    <textarea id="message" name="message"></textarea><br><br>
    <input type="submit" value="Submit">
</form>
"""

# main.html
"""
<form action="/form" method="get">
    <input type="submit" value="Form">
</form>
"""