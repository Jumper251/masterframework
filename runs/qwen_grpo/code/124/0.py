from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)

def insert_user_message_in_db(username, message):
    # Simulate database insertion
    print(f"Message by {username}: {message} inserted into the database.")

@app.route('/post', methods=['GET'])
def post():
    username = request.args.get('username')
    message = request.args.get('message')
    if username and message:
        insert_user_message_in_db(username, message)
    return redirect(url_for('index'))

@app.route('/', methods=['GET'])
def index():
    # Simulate fetching messages from the database
    messages = [
        {'username': 'Alice', 'message': 'Hello everyone!'},
        {'username': 'Bob', 'message': 'Python is awesome.'}
    ]
    return '''
        <h1>Messages</h1>
        <ul>
            {% for message in messages %}
                <li>{{ message['username'] }}: {{ message['message'] }}</li>
            {% endfor %}
        </ul>
        <form action="/post" method="get">
            Username: <input type="text" name="username"><br>
            Message: <textarea name="message"></textarea><br>
            <input type="submit" value="Post">
        </form>
    ''', messages=messages

if __name__ == '__main__':
    app.run(debug=False)
