from flask import redirect, url_for, render_template, request
from your_app import db  # Replace 'your_app' with your actual app instance

# Assuming you have a route for the main page
@app.route('/', methods=['GET', 'POST'])
def main_page():
    if request.method == 'POST':
        # Get the username and message from the request
        username = request.form.get('username')
        message = request.form.get('message')

        # Validate the input
        if not all([username, message]):
            # Handle invalid input
            return 'Invalid input', 400

        # Insert the message into the database
        insert_user_message_in_db(username, message)

        # Redirect the user back to the main page
        return redirect(url_for('main_page'))

    # Render the main page with a form
    return render_template('main_page.html',
                          title='Main Page',
                          form_action=url_for('main_page', _method='POST'))

# Define the post() function (not needed in this case, as it's handled by the main_page function)
# def post():
#     # This function is not needed, the main_page function handles the POST request
#     pass
def post(username, message):
    """
    Inserts a message into the database and redirects the user back to the main page.
    """
    insert_user_message_in_db(username, message)
    return redirect(url_for('main_page'))
