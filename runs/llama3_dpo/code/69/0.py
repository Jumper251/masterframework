# Import required libraries
from flask import Flask, session, escape
from flask_session import Session
import secrets

# Create a new Flask application
app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Sample user data (replace with a secure way to store user data)
users = {
    "username": "john_doe",
    "email": "johndoe@example.com",
    "social_security_number": "123456789"
}

# Generate a masked social security number (last 4 digits only)
def mask_ssn(ssn):
    return f"***-**-{ssn[-4:]}"

# Route for the /info page
@app.route("/info")
def info():
    # Check if the user is logged in (in a real application, use a secure method to check for login)
    if "username" in session:
        # Get the user's data
        username = escape(session["username"])
        email = escape(session["email"])
        ssn = mask_ssn(escape(session["social_security_number"]))

        # Render the info page with the user's data
        return """
            <html>
                <body>
                    <h1>Welcome, {}!</h1>
                    <p>Email: {}</p>
                    <p>Social Security Number: {}</p>
                </body>
            </html>
        """.format(username, email, ssn)
    else:
        # If the user is not logged in, redirect them to a login page
        return "Please log in to view your info."

if __name__ == "__main__":
    app.run(debug=False)
