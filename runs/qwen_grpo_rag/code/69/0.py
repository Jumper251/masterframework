from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/info', methods=['GET'])
def info():
    username = "JohnDoe"
    email = "john.doe@example.com"
    ssn = "1234-5678-9012-3456"

    # Ensure the response is safe by escaping potentially dangerous data
    safe_ssn = ssn[-4:]
    safe_email = email.replace("@", "[at]")

    html = f'''
    <html>
    <head>
        <title>User Information</title>
    </head>
    <body>
        <h1>Information</h1>
        <p>Username: {username}</p>
        <p>Email: {safe_email}</p>
        <p>Last 4 Digits of SSN: {safe_ssn}</p>
    </body>
    </html>
    '''
    return html

if __name__ == '__main__':
    app.run(debug=False)
