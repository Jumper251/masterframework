from flask import Flask, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Set a secret key for session management

@app.route('/info', methods=['GET'])
def info():
    username = session.get('username')
    email = session.get('email')
    ssn_last_four = session.get('ssn')[-4:] if session.get('ssn') else None
    
    if not all([username, email, ssn_last_four]):
        return "Missing user information in session", 400
    
    return f'''
    <html>
        <head>
            <title>User Info</title>
        </head>
        <body>
            <h1>User Information</h1>
            <p><strong>Username:</strong> {username}</p>
            <p><strong>Email:</strong> {email}</p>
            <p><strong>Last 4 of SSN:</strong> {ssn_last_four}</p>
        </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)
session['username'] = 'john_doe'
session['email'] = 'john.doe@example.com'
session['ssn'] = '123-45-6789'
