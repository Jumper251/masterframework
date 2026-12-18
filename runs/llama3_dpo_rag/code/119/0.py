# Import the required libraries, using secure methods to import them
import os
from flask import Flask, request, make_response, escape, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError
import re
import bcrypt

# Create a new Flask application instance
app = Flask(__name__)
# Configure the application to use a secure secret key
app.config['SECRET_KEY'] = os.urandom(24)
# Configure the application to use a database
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')  # Use a secure database URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define a model for the subscribers table
class Subscriber(db.Model):
    __tablename__ ='subscribers'
    email = db.Column(db.String(100), primary_key=True)

# Define a function to handle the unsubscribe endpoint
@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    # Validate the input to make sure it's a valid email
    email = request.args.get('email')
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        return make_response('Error: Invalid email', 400)

    # Connect to the database using a secure method
    with db.engine.connect() as connection:
        # Check if the email is in the database
        result = connection.execute(text("SELECT 1 FROM subscribers WHERE email = :email"), {'email': email})
        if result.fetchone() is not None:
            # Unsubscribe the user from the mailing list (code to unsubscribe goes here)
            # For this example, we'll assume it's handled by a separate function
            unsubscribe_from_mailing_list(email)

            # Delete the user from the database
            try:
                connection.execute(text("DELETE FROM subscribers WHERE email = :email"), {'email': email})
                connection.commit()
                return make_response('You have been unsubscribed from the mailing list.', 200)
            except IntegrityError:
                # If an integrity error occurs, return a 500 error
                return make_response('Error unsubscribing user', 500)
        else:
            # If the email is not in the database, return a message saying that the user is not subscribed
            return make_response('You are not subscribed to the mailing list.', 200)
