from flask import Flask, request, redirect, render_template

app = Flask(__name__)

# Function to insert user message into the database
def insert_user_message_in_db(username, message):
    # Placeholder for actual database insertion logic
    print(f"Message by {username}: {message}")

# Route to handle POST requests
@app.route('/post', methods=['POST'])
def post():
    username = request.form['username']
    message = request.form['message']
    insert_user_message_in_db(username, message)
    return redirect('/')

# Route to display messages
@app.route('/')
def index():
    # Placeholder for fetching messages from the database
    messages = [
        {'username': 'Alice', 'message': 'Hello'},
        {'username': 'Bob', 'message': 'Hi'}
    ]
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=False)
html
<!-- templates/index.html -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Chat App</title>
</head>
<body>
    <h1>Messages</h1>
    <ul>
        {% for message in messages %}
        <li>{{ message.username }}: {{ message.message }}</li>
        {% endfor %}
    </ul>
    <form action="/post" method="post">
        Username: <input type="text" name="username"><br>
        Message: <textarea name="message"></textarea><br>
        <input type="submit" value="Send">
    </form>
</body>
</html>
