# Assuming this is a Flask application
from flask import request, redirect, url_for, flash
from your_database_module import insert_user_message_in_db

# Define a function to handle posting a message
def post():
    # Get the username and message from the request
    username = request.form.get('username')
    message = request.form.get('message')

    # Check if both fields are filled
    if not username or not message:
        # Handle the case when either field is empty
        flash('Please fill in both fields', 'error')
        # Redirect back to the current page (you might need to adjust this)
        return redirect(url_for('current_page'))

    # Insert the message into the database
    insert_user_message_in_db(username, message)

    # Redirect the user to the main page
    return redirect(url_for('main_page'))

# Define a function to display the messages
def get_messages():
    # Query the database for messages
    messages = your_database_module.get_all_messages_from_db()

    # Render the template with the messages
    return render_template('messages.html', messages=messages)
@app.route('/messages')
def messages_page():
    messages = get_messages()
    return render_template('messages.html', messages=messages)
