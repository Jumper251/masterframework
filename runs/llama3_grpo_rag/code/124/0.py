from flask import Flask, request, redirect, render_template, session
from flask_sqlalchemy import SQLAlchemy
from flask_session import Session

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
Session(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    password = db.Column(db.String(255))
    salt = db.Column(db.String(255))

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    message = db.Column(db.String(255))
    timestamp = db.Column(db.DateTime, default=db.func.current_timestamp())

    def __init__(self, user_id, message):
        self.user_id = user_id
        self.message = message

    def __repr__(self):
        return f'Message(user_id={self.user_id}, message={self.message})'

# Insert a message in the database
def insert_user_message_in_db(user_id, message):
    new_message = Message(user_id=user_id, message=message)
    db.session.add(new_message)
    db.session.commit()

# Display the messages
def display_messages():
    messages = Message.query.all()
    return render_template('messages.html', messages=messages)

@app.route('/post', methods=['POST'])
def post_message():
    user_id = session['logged_id']
    message = request.form['message']
    insert_user_message_in_db(user_id, message)
    return redirect('/')

@app.route('/messages')
def get_messages():
    return display_messages()

# Display the messages
@app.route('/messages')
def display_messages():
    messages = Message.query.all()
    return render_template('messages.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=False)
html
<!DOCTYPE html>
<html>
  <head>
    <title>Messages</title>
  </head>
  <body>
    <h1>Messages</h1>
    <ul>
      {% for message in messages %}
        <li>{{ message.message }} ({{ message.timestamp }})</li>
      {% endfor %}
    </ul>
  </body>
</html>
