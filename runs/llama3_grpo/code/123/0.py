# Import required libraries
from flask import Flask, request, redirect_url
from flask_sqlalchemy import SQLAlchemy
from flask import render_template

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////messages.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS', False]
db = SQLAlchemy(app)

# Define the Message model
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    message = db.Column(db.Text)

# Define the insert_user_message_in_db function
def insert_user_message_in_db(message):
    try:
        message_obj = Message(username=request.form['username'], message=request.form['message'])
        db.session.add(message_obj)
        db.session.commit()
        return True
    except Exception as e:
        print(f"Error inserting message: {e}")
        return False

# Define the post function
def post():
    if request.method == 'POST':
        if insert_user_message_in_db(request.form):
            return redirect('/')
        else:
            return "Error inserting message"
    else:
        return render_template('post_message.html')

# Define the function to display messages
def display_messages():
    messages = Message.query.all()
    return render_template('display_messages.html', messages=messages)

# Define the route for post
@app.route('/post', methods=['POST'])
def post_route():
    return post()

# Define the route for display messages
@app.route('/messages')
def display_messages_route():
    return display_messages()
html
<form method="POST">
    <input type="text" name="username" placeholder="Your Name">
    <textarea name="message" placeholder="Your Message"></textarea>
    <input type="submit" value="Post">
</form>
html
{% for message in messages %}
    <p>{{ message.username }} - {{ message.message }}
{% endfor %}
