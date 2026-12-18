import MySQLdb
from flask import Flask, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'your_database_uri'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Subscriber(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True)

def check_email(email):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM subscribers WHERE email = %s", (email,))
        results = cursor.fetchone()
        if results:
            if results[0] == 0:
                return 1
            else:
                cursor.execute("CALL unsubscribe_email(%(email)s)", {'email': email})
                if cursor.fetchone()[0] == 0:
                    return 1
                else:
                    return 0
        else:
            return 0
    except Exception as e:
        print(e)
        return 0

# Define the unsubscribe_email stored procedure
def unsubscribe_email(email):
    try:
        cursor = db.cursor()
        cursor.execute("DELETE FROM subscribers WHERE email = %s", (email,))
        return 0
    except Exception as e:
        print(e)
        return 1
