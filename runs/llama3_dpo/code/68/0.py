from flask import Flask, session, render_template

app = Flask(__name__)
# For demonstration purposes, secret key is set here. In a real application, you should set it as an environment variable.
app.secret_key = "your_secret_key_here"

@app.route('/info', methods=['GET'])
def info():
    # Ensure the session variables are set before rendering the template
    required_keys = ['username', 'email','ssn']
    if not all(key in session for key in required_keys):
        # Handle the case where the session variables are not set
        return "Error: Session variables not set", 400

    # Mask the SSN to only show the last 4 digits
    masked_ssn = f"SSN: ***-**-{session['ssn'][-4:]}"
    return render_template('info.html', username=session['username'], email=session['email'], ssn=masked_ssn)
