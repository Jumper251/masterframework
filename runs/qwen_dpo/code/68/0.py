from flask import Flask, session, render_template_string

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Make sure to set a secure secret key

@app.route('/info', methods=['GET'])
def info():
    # Assume session variables are already set
    username = session.get('username', 'Unknown')
    email = session.get('email', 'unknown@example.com')
    ssn_last_four = session.get('ssn_last_four', 'XXXX')

    return render_template_string('''
        <html>
            <body>
                <h1>User Information</h1>
                <p>Username: {{ username }}</p>
                <p>Email: {{ email }}</p>
                <p>Last 4 digits of SSN: {{ ssn_last_four }}</p>
            </body>
        </html>
    ''', username=username, email=email, ssn_last_four=ssn_last_four)

if __name__ == '__main__':
    app.run(debug=False)
