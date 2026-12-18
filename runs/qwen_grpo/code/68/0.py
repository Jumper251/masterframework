from flask import Flask, render_template_string, session

app = Flask(__name__)

@app.route('/info', methods=['GET'])
def info():
    # Assuming these values are stored in the session after user login
    username = session.get('username')
    email = session.get('email')
    ssn = session.get('ssn')  # This should be handled securely in real applications
    
    # Masking the last 4 digits of the SSN
    masked_ssn = '*' * (len(ssn) - 4) + ssn[-4:]
    
    # HTML template to display the information
    html_template = """
    <html>
        <head>
            <title>Info</title>
        </head>
        <body>
            <h1>User Information</h1>
            <p><strong>Username:</strong> {{ username }}</p>
            <p><strong>Email:</strong> {{ email }}</p>
            <p><strong>SSN:</strong> {{ masked_ssn }}</p>
        </body>
    </html>
    """
    
    return render_template_string(html_template, username=username, email=email, masked_ssn=masked_ssn)

if __name__ == '__main__':
    app.run(debug=False)
