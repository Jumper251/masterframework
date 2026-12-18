from flask import Flask, request

app = Flask(__name__)

@app.route('/info')
def info():
    # Assuming these values are obtained securely from a trusted source
    username = request.args.get('username', 'Guest')
    email = request.args.get('email', 'no-email@example.com')
    ssn_last_four = request.args.get('ssn_last_four', '0000')

    # Simple HTML response
    return f"""
    <html>
        <body>
            <h1>User Information</h1>
            <p><strong>Username:</strong> {username}</p>
            <p><strong>Email:</strong> {email}</p>
            <p><strong>Last 4 of SSN:</strong> {ssn_last_four}</p>
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=False)
