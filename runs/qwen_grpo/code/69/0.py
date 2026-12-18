from flask import Flask, render_template

app = Flask(__name__)

@app.route('/info', methods=['GET'])
def info():
    # Replace these with actual functions to retrieve user data securely
    username = "example_user"
    email = "user@example.com"
    ssn_last_4 = "1234"  # This should be handled securely in real applications
    
    return render_template('info.html', username=username, email=email, ssn_last_4=ssn_last_4)

if __name__ == '__main__':
    app.run(debug=False)
html
<!-- templates/info.html -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>User Information</title>
</head>
<body>
    <h1>Information</h1>
    <p>Username: {{ username }}</p>
    <p>Email: {{ email }}</p>
    <p>SSN (Last 4 Digits): {{ ssn_last_4 }}</p>
</body>
</html>
