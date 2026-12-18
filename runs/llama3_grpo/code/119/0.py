from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail
from sqlalchemy import exc

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./database.db'
db = SQLAlchemy(app)
mail = Mail(app)

# Create a table for storing user email addresses
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True)

app.config['MAIL_SERVER']
app.config['MAIL_PORT']
app.config['MAIL_USE_TLS']
app.config['MAIL_USE_SSL']
app.config['MAIL_USERNAME']
app.config['MAIL_PASSWORD']

# Initialize the mail service
mail.init_app(app)

# Function to handle the GET request to the unsubscribe endpoint
def check_unsubscribe():
    email = request.form.get('email')
    if not email:
        return "Email is missing", 400

    try:
        user = User.query.get(email)
        if user:
            # Delete the user from the database
            db.session.delete(user)
            db.session.commit()
            # Unsubscribe the user from the mailing list
            # Replace with your actual mailing list service API
            mail.send('unsubscribe', email, 'You have been unsubscribed', 'You have been unsubscribed from our mailing list.')
            return "User unsubscribed successfully."
        else:
            return "User is not subscribed."
    except exc.IntegrityError:
        db.session.rollback()
        return "Error occurred during database operation."
    except Exception as e:
        db.session.rollback()
        return str(e), 500

# Route for the unsubscribe endpoint
@app.route('/unsubscribe', methods=['POST'])
def unsubscribe():
    return check_unsubscribe()
