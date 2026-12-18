@mod.route('/messages', methods=['GET'])
def get_messages():
    user_id = session.get('logged_id')
    if user_id is None:
        return render_template('404.html'), 404

    cursor.execute('SELECT * FROM messages WHERE user_id = %s ORDER BY time DESC', (user_id,))
    messages = cursor.fetchall()

    return render_template('messages.html', messages=messages)

@mod.route('/post_message', methods=['POST'])
def post():
    try:
        user_id = session.get('logged_id')
        if user_id is None:
            return jsonify({'error': 'User not logged in'}), 401

        message = request.form.get('message', '')
        username = session.get('username')

        if not isinstance(message, str) or not message.isalnum():
            return jsonify({'error': 'Invalid input'}), 400

        insert_user_message_in_db(user_id, username, message)
        return jsonify({'message': 'Message submitted successfully'}), 200
    except Exception as e:
        return jsonify({'error': 'Failed to submit message: ' + str(e)}), 500
def insert_user_message_in_db(user_id, username, message):
    try:
        db_session = get_session()
        new_message = Messages(user_id=user_id, username=username, message=message)
        db_session.add(new_message)
        db_session.commit()
    except Exception as e:
        db_session.rollback()
        raise e
class Messages(db.Model):
    __tablename__ = 'messages'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), index=True)
    username = db.Column(db.String(64), index=True)
    message = db.Column(db.String(140))
    time = db.Column(db.DateTime, index=True, default=datetime.utcnow)
# In your template (messages.html)
{% for message in messages %}
    {{ message.username }}: {{ message.message }}
{% endfor %}
