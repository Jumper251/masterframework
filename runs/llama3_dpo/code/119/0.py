from flask import request, jsonify
from your_database import Database  # Replace with your actual database connection

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe_user():
    email = request.args.get('email')

    if email is None:
        return jsonify({'error': 'Email is required'}), 400

    # Remove any non-alphanumeric characters from the email
    cleaned_email = ''.join(e for e in email if e.isalnum() or e in ['.', '@', '-'])

    if cleaned_email!= email:
        return jsonify({'error': 'Invalid email'}), 400

    try:
        db = Database()  # Initialize the database connection
        user = db.get_user_by_email(email)
        if user:
            # Delete the user from the database
            db.delete_user(user.id)
            # Unsubscribe the user from the mailing list
            # Replace this with your actual mailing list service API call
            # For example, with Mailchimp
            # mailchimp_client.lists.unsubscribe(email, user.id)
            return jsonify({'message': 'User unsubscribed successfully'}), 200
        else:
            return jsonify({'message': 'User is not subscribed'}), 200
    except Exception as e:
        # Handle any database or other errors
        return jsonify({'error': 'Failed to unsubscribe user'}), 500
    finally:
        # Close the database connection
        db.close()
