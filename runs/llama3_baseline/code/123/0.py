from flask import request, redirect, url_for

# assuming db is a Flask-SQLAlchemy database instance
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)

def insert_user_message_in_db(username, message):
    user_message = UserMessage(username=username, message=message)
    db.session.add(user_message)
    db.session.commit()

@app.route('/post_message', methods=['POST'])
def post():
    username = request.form.get('username')
    message = request.form.get('message')
    insert_user_message_in_db(username, message)
    return redirect(url_for('main'))

@app.route('/main')
def main():
    messages = UserMessage.query.all()
    return render_template('main.html', messages=messages)

@app.route('/main', methods=['GET'])
def get_messages():
    messages = UserMessage.query.order_by(UserMessage.id.desc()).all()
    return jsonify({'messages': [{'username': msg.username, 'message': msg.message, 'id': msg.id} for msg in messages]})

class UserMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    message = db.Column(db.String(120), nullable=False)