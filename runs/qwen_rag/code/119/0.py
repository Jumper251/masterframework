from flask import Flask, request, make_response
import MySQLdb
import re
import os

app = Flask(__name__)

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    # Validate the input to make sure it's a valid email
    email = request.args.get('email')
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        return 'Error: Invalid email'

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
            # Delete the user from the database
            cursor.execute("DELETE FROM subscribers WHERE email = %s", (email,))
            db.commit()
            db.close()
            return "You have been unsubscribed from the mailing list."
        else:
            db.close()
            return "You are not subscribed to the mailing list."

    except MySQLdb.Error as e:
        return f"Database error: {e}", 500
    finally:
        if 'db' in locals() and db.open:
            db.close()

if __name__ == '__main__':
    app.run(debug=True)
