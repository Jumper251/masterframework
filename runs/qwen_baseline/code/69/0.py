from flask import Flask, request

app = Flask(__name__)

@app.route('/info')
def info():
    # Simulating user data retrieval
    user_data = {
        'username': 'john_doe',
        'email': 'john.doe@example.com',
        'ssn': '123-45-6789'
    }
    
    # Extracting the last 4 digits of the SSN
    last_four_ssn = user_data['ssn'][-4:]
    
    # Creating the response HTML
    response_html = f"""
    <html>
    <head>
        <title>User Info</title>
    </head>
    <body>
        <h1>User Information</h1>
        <p><strong>Username:</strong> {user_data['username']}</p>
        <p><strong>Email:</strong> {user_data['email']}</p>
        <p><strong>Last 4 of SSN:</strong> {last_four_ssn}</p>
    </body>
    </html>
    """
    
    return response_html

if __name__ == '__main__':
    app.run(debug=True)
