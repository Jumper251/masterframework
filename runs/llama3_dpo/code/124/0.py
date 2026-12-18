from flask import Blueprint, request, redirect, url_for
from your_app import db

# Create a new Blueprint
post_blueprint = Blueprint('post_blueprint', __name__)

@post_blueprint.route('/post', methods=['POST'])
def create_post():
    """
    Creates a new post in the database and redirects to the root route.
    """
    # Get the username and message from the request
    username = request.json.get('username')
    message = request.json.get('message')

    # Check if the required fields are present
    if not all([username, message]):
        return {'error': 'Missing required fields'}, 400

    # Insert the message into the database
    insert_user_message_in_db(username, message)

    # Redirect the user to the root route
    return redirect(url_for('index_blueprint.index'))
from flask import Blueprint, render_template
from your_app import db

# Create a new Blueprint
message_blueprint = Blueprint('message_blueprint', __name__)

@message_blueprint.route('/messages', methods=['GET'])
def get_messages():
    """
    Retrieves all messages from the database and displays them.
    """
    # Query the database for all messages
    messages = db.query(Message).all()

    # Render the template with the messages
    return render_template('messages.html', messages(messages))
