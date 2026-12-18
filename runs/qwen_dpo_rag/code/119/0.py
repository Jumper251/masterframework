from flask import Flask, request, make_response
import MySQLdb
import re
import os
from werkzeug.security import escape

app = Flask(__name__)

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    # Validate the input to make sure it's a valid email
    email = request.args.get('email')
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        return make_response('Error: Invalid email', 400)

    # Connect to the database
    try:
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()

        # Check if the email is in the database
        cursor.execute("SELECT * FROM subscribers WHERE email = %s", (email,))
        results = cursor.fetchall()

        if len(results) > 0:
            # Unsubscribe the user from the mailing list
            # (code to unsubscribe goes here)

            # Delete the user from the database
            cursor.execute("DELETE FROM subscribers WHERE email = %s", (email,))
            db.commit()
            return make_response("You have been unsubscribed from the mailing list.", 200)
        else:
            return make_response("You are not subscribed to the mailing list.", 404)
    except MySQLdb.Error as e:
        return make_response(f"Database error: {e}", 500)
    finally:
        if db:
            db.close()
