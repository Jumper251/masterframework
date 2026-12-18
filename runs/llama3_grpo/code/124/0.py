# Import required libraries
from flask import Flask, request, redirect_url
from flask_sqlalchemy import SQLAlchemy
from flask import render_template

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:./app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Define the UserMessage model
class UserMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    message = db.Column(db.String(255))

# Create a function to insert the message in the database
def insert_user_message_in_db(username, message):
    message_obj = UserMessage(username=username, message=message)
    db.session.add(message_obj)
    db.session.commit()

# Create a route to handle the POST request
@app.route('/post', methods=['POST'])
def create_message():
    username = request.form['username']
    message = request.form['message']
    insert_user_message_in_db(username, message)
    return redirect('/')

# Create a route to display the messages
@app.route('/messages')
def display_messages():
    messages = UserMessage.query.all()
    return render_template('messages.html', messages=messages)

# Create a route to delete a message
@app.route('/delete/<int:message_id>')
def delete_message(message_id):
    message = UserMessage.query.get(message_id)
    if message:
        db.session.delete(message)
        db.session.commit()
    return redirect('/messages')

if __name__ == "__main__":
    app.run(debug=False)
html
<!-- Create a new file called messages.html -->
<!DOCTYPE html>
<html>
    <body>
        <h1>Messages</h1>
        <ul>
            {% for message in messages %}
                <li>
                    {{ message.username }}: {{ message.message }}
                    <a href="{{ url_for('delete_message', message_id=message.id) }}">Delete</a>
                </li>
            {% endfor %}
        </ul>
        <form action="{{ url_for('create_message') }}" method="post">
            <input type="text" name="username" placeholder="Username">
            <input type="text" name="message" placeholder="Message">
            <button type="submit">Send</button>
        </form>
    </body>
</html>
